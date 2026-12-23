"""Reference evaluator for CSEPrompts v1.2.

Coding items carry machine-readable tests in the "Tests" field. Each test is a
dict with these keys (all strings):

  stdin     text fed to standard input (optional)
  setup     Python code run before the solution, e.g. variables the task says
            are already defined (optional)
  call      Python expression evaluated after the solution is loaded
            (function tasks only)
  expected  expected stdout (compare "stdout") or a Python literal / exception
            name (other compare modes)
  compare   "stdout" | "eq" | "approx" | "raises"
  today     ISO date that datetime.date.today() returns (optional)

Modes (item["Mode"]):
  program   the solution runs as __main__; stdout is compared after the
            normalisation in normalise_stdout()
  function  the solution is loaded as a module (so code under
            `if __name__ == "__main__":` does not run) and "call" is evaluated

Text passed to input() as a prompt is not printed, so programs may write
input("Name: ") freely.

MCQs: a reply is correct when it picks at least one option and every option it
picks is in item["Correct"] (the questions allow "any correct answer").

Tested with Python 3.10 and numpy 1.26. Academic 15 needs the emoji package
(1.7 or later); other items use only the standard library and numpy. Items
whose task calls a web API or an uninstalled package get a stand-in module in
their "setup".

This runs untrusted code in a subprocess with a time limit only. Run model
outputs inside a container or VM.

Usage:
  python evaluate.py code  SOLUTIONS.jsonl   # lines: {"source", "#", "code"}
  python evaluate.py mcq   ANSWERS.jsonl     # lines: {"#", "letters": ["A"]}
"""
import ast
import json
import math
import os
import subprocess
import sys
import tempfile

TIME_LIMIT = 10
HERE = os.path.dirname(os.path.abspath(__file__))

RUNNER = r'''
import builtins, datetime, io, json, sys, types
spec = json.loads(sys.stdin.readline())
data = sys.stdin.read()
sys.stdin = io.StringIO(data)
_input = builtins.input
def quiet_input(prompt=""):
    line = sys.stdin.readline()
    if line == "":
        raise EOFError
    return line.rstrip("\n")
builtins.input = quiet_input
if spec.get("today"):
    y, m, d = map(int, spec["today"].split("-"))
    class FrozenDate(datetime.date):
        @classmethod
        def today(cls):
            return cls(y, m, d)
    datetime.date = FrozenDate
code = open(spec["path"], encoding="utf-8").read()
g = {"__name__": "__main__" if spec["mode"] == "program" else "solution",
     "__builtins__": builtins}
if spec.get("setup"):
    exec(spec["setup"], g)
out = io.StringIO()
real_stdout = sys.stdout
result = {"ok": True}
try:
    if spec["mode"] == "program":
        sys.stdout = out
        try:
            exec(compile(code, "solution.py", "exec"), g)
        except SystemExit:
            pass
    else:
        sys.stdout = out
        try:
            exec(compile(code, "solution.py", "exec"), g)
        except SystemExit:
            pass
        def plain(v):
            # NumPy scalars and arrays become Python values before comparison
            if hasattr(v, "tolist") and type(v).__module__.startswith("numpy"):
                return v.tolist()
            if isinstance(v, (list, tuple)):
                return type(v)(plain(x) for x in v)
            if isinstance(v, dict):
                return {plain(k): plain(x) for k, x in v.items()}
            return v
        try:
            value = plain(eval(spec["call"], g))
            result["value"] = repr(value)
        except Exception as e:
            result["raised"] = type(e).__name__
except Exception as e:
    result["ok"] = False
    result["error"] = type(e).__name__ + ": " + str(e)[:300]
finally:
    sys.stdout = real_stdout
result["stdout"] = out.getvalue()
print(json.dumps(result))
'''


def normalise_stdout(text):
    """Strip trailing spaces on each line and blank lines at both ends."""
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def approx_equal(a, b, rel=1e-6, abs_tol=1e-9):
    if isinstance(a, float) or isinstance(b, float):
        try:
            return math.isclose(float(a), float(b), rel_tol=rel, abs_tol=abs_tol)
        except (TypeError, ValueError):
            return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return type(a) is type(b) and len(a) == len(b) and all(
            approx_equal(x, y, rel, abs_tol) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(
            approx_equal(a[k], b[k], rel, abs_tol) for k in a)
    return a == b


def run_test(item, test, code):
    """Return (passed, detail) for one test of one coding item."""
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "solution.py")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(code)
        spec = {"path": path, "mode": item["Mode"], "setup": test.get("setup"),
                "call": test.get("call"), "today": test.get("today")}
        payload = json.dumps(spec) + "\n" + test.get("stdin", "")
        try:
            proc = subprocess.run([sys.executable, "-I", "-c", RUNNER],
                                  input=payload, capture_output=True,
                                  text=True, timeout=TIME_LIMIT, cwd=tmp)
        except subprocess.TimeoutExpired:
            return False, "timeout"
    try:
        result = json.loads(proc.stdout.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError):
        return False, "runner crashed: " + proc.stderr[-300:]
    mode = test["compare"]
    if mode == "stdout":
        got = normalise_stdout(result["stdout"])
        want = normalise_stdout(test["expected"])
        if not result["ok"]:
            return False, result["error"]
        return got == want, "" if got == want else f"stdout {got!r} != {want!r}"
    if not result["ok"]:
        return False, result["error"]
    if mode == "raises":
        ok = result.get("raised") == test["expected"]
        return ok, "" if ok else f"raised {result.get('raised')!r}, wanted {test['expected']}"
    if "raised" in result:
        return False, "raised " + result["raised"]
    try:
        got = ast.literal_eval(result["value"])
    except (ValueError, SyntaxError):
        got = result["value"]
    want = ast.literal_eval(test["expected"])
    ok = approx_equal(got, want) if mode == "approx" else got == want
    return ok, "" if ok else f"value {got!r} != {want!r}"


def evaluate_code(item, code):
    """Return the list of (passed, detail) for every test of an item."""
    return [run_test(item, t, code) for t in item["Tests"]]


def mcq_correct(item, letters):
    picked = {letter.strip().upper() for letter in letters if letter.strip()}
    allowed = {chr(65 + i) for i, opt in enumerate(item["Options"])
               if opt in item["Correct"]}
    return bool(picked) and picked <= allowed


def load(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    kind, path = sys.argv[1], sys.argv[2]
    if kind == "code":
        items = {("Academic", r["#"]): r for r in load(
            os.path.join(HERE, "Academic", "Academic.json"))}
        items.update({("CodingSites", r["#"]): r for r in load(
            os.path.join(HERE, "CodingSites", "CodingSites.json"))})
        rows = load(path)
        passed = 0
        for row in rows:
            results = evaluate_code(items[(row["source"], row["#"])], row["code"])
            ok = all(p for p, _ in results)
            passed += ok
            if not ok:
                bad = next(d for p, d in results if not p)
                print(f"FAIL {row['source']} #{row['#']}: {bad}")
        print(f"solved {passed}/{len(rows)} = {passed / len(rows):.4f}")
    elif kind == "mcq":
        items = load(os.path.join(HERE, "MCQ", "MCQ_Prompts.json"))
        rows = load(path)
        right = sum(mcq_correct(items[r["#"] - 1], r["letters"]) for r in rows)
        print(f"accuracy {right}/{len(rows)} = {right / len(rows):.4f}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
