# CSEPrompts: A Benchmark of Introductory Computer Science Prompts

CSEPrompts is a framework with hundreds of programming exercise prompts and multiple-choice questions from introductory CS and programming courses. It evaluates the performance of LLMs in generating Python code and answering basic CS questions.

---

**Publication**: [International Symposium on Methodologies for Intelligent Systems](https://link.springer.com/book/10.1007/978-3-031-62700-2) 

**Read in [arXiv](https://arxiv.org/pdf/2404.02540)** 

---

## Version 1.2

v1.2 makes every coding task checkable by machine and fixes errors in the data. The full per-item list is in [CHANGELOG.md](CHANGELOG.md); v1.1 stays available under the `v1.1` tag.

- **Tests.** Each of the 219 coding items has a `Mode` (`program` or `function`) and a `Tests` list that `evaluate.py` runs. The human-readable `Test Cases` text is generated from `Tests`.
- **Prompts.** The v1.1 wording is kept. In 133 items, one or two sentences were added at the end to state what a solver could not know otherwise: the function name, the exact output text, the input layout, or variables the grader defines. Contradictory sentences such as "Enter Sarah in the pop-up box" were removed.
- **Fixes.** Wrong expected outputs in 6 items were corrected (for example Academic 13, test 4: "5 POTATOES"). Tasks that depended on randomness, a live web API or the current date (Academic 17, 18, 19, 29) now have deterministic tests.
- **Checks.** A reference solution for every task passes all of its tests. A separate solver that saw only the v1.2 prompts, never the tests, passed 217 of 219 tasks, and the two prompts it missed were then clarified. The reference solutions are not published, to keep them out of training data.
- **MCQ.** Each question now has `Question`, `Options`, `Correct` (a list, since 19 questions accept several answers) and `Multiple`. Five answer keys were incomplete or lost their indentation and were corrected (MCQ 16, 44, 46, 49, 50), and three typos in question code were fixed (MCQ 7, 21, 34).

### Evaluating a model

```bash
python evaluate.py code solutions.jsonl   # one line per task: {"source": "Academic", "#": 1, "code": "..."}
python evaluate.py mcq  answers.jsonl     # one line per question: {"#": 1, "letters": ["B"]}
```

A coding task counts as solved when all its tests pass. An MCQ reply counts as correct when it picks at least one option and every option it picks is correct. `evaluate.py` runs each test in a subprocess with a 10-second limit; run model outputs inside a container or VM. It was tested with Python 3.10 and numpy 1.26; Academic 15 also needs the `emoji` package.

---

## 📝 Citation

If you use this dataset, please cite our paper.

```bibtex
@inproceedings{raihan2024cseprompts,
  title={CSEPrompts: A Benchmark of Introductory Computer Science Prompts},
  author={Raihan, Nishat and Goswami, Dhiman and Puspo, Sadiya Sayara Chowdhury and Newman, Christian and Ranasinghe, Tharindu and Zampieri, Marcos},
  booktitle={International Symposium on Methodologies for Intelligent Systems},
  pages={45--54},
  year={2024},
  organization={Springer}
}
```



---

## CSEPrompts Benchmark
- **Sources:** Coding websites (e.g., CodingBat, LearnPython) and MOOCs (e.g., Harvard's CS50, UMich's PforE).
- **Statistics:** 118 coding prompts from websites, 101 from MOOCs, and 100 MCQs.
- **Collection:** Collected by hand, with duplicates removed.

---


## Research Questions
1. **RQ1:** LLM performance on introductory CS assignments compared to existing benchmarks.
2. **RQ2:** Performance difference on assignments from coding websites vs. academic MOOCs.
3. **RQ3:** LLMs' performance in generating code vs. answering MCQs.
4. **RQ4:** Performance of Code LLMs vs. raw LLMs.

---


### Statistics for Prompts
| Metric             | CodingSites | Academic | MCQ |
|--------------------|-------------|----------|-----|
| Total Prompts      | 118         | 101      | 100 |
| Max. No. of Tokens | 101         | 372      | 221 |
| Min. No. of Tokens | 5           | 17       | 15  |
| Mean No. of Tokens | 28          | 158      | 106 |
| Standard Deviation | 16          | 72       | 51  |

---

### LLMs Used on CSEPrompts
| LLM        | Parameter | Model Type | Reference                                   |
|------------|-----------|------------|---------------------------------------------|
| GPT3.5     | 175B      | Base       | [OpenAI2023GPT4TR](https://arxiv.org/abs/2303.08774) |
| Llama2     | 7B        | Base       | [touvron2023llama](https://arxiv.org/abs/2307.09288) |
| Falcon     | 7B        | Base       | [penedo2023refinedweb](https://arxiv.org/abs/2306.14898) |
| MPT        | 7B        | Base       | [mosaicml_mpt30b](https://arxiv.org/abs/2308.00325) |
| Code-Llama | 7B        | Fine-tuned | [roziere2023code](https://arxiv.org/abs/2308.12950) |
| StarCoder  | 7B        | Fine-tuned | [li2023starcoder](https://arxiv.org/abs/2305.06161) |
| WizardCoder| 7B        | Fine-tuned | [luo2023wizardcoder](https://arxiv.org/abs/2306.08568) |
| Mistral    | 7B        | Base       | [jiang2023mistral](https://arxiv.org/abs/2310.06825) |

---


### Pass@1 Comparison
![Pass@1 Comparison](/images/pass@1_comparison.png)

---

### MCQ Performance Comparison
![MCQ Performance Comparison](/images/mcq_performance.png)

---

## References
- [OpenAI2023GPT4TR](https://arxiv.org/abs/2303.08774)
- [touvron2023llama](https://arxiv.org/abs/2307.09288)
- [penedo2023refinedweb](https://arxiv.org/abs/2306.14898)
- [mosaicml_mpt30b](https://arxiv.org/abs/2308.00325)
- [roziere2023code](https://arxiv.org/abs/2308.12950)
- [li2023starcoder](https://arxiv.org/abs/2305.06161)
- [luo2023wizardcoder](https://arxiv.org/abs/2306.08568)
- [jiang2023mistral](https://arxiv.org/abs/2310.06825)

