# Changelog

## v1.2 (2026-12)

This release makes every coding task machine-checkable and fixes errors found while writing a reference solution for each of the 219 coding tasks.

- Each coding item now has `Mode` and `Tests` fields read by `evaluate.py`. `Test Cases` is regenerated from `Tests` so the two never disagree.
- Prompts keep their v1.1 wording. Where a task could not be solved without guessing (a function name, the output wording, the input layout, a variable defined by the grader), one or two sentences were added at the end of the prompt. They state the interface only and never the algorithm.
- A few sentences were edited or removed because they contradicted the tests or the task (for example "Enter Sarah in the pop-up box"). Each edit is listed below.
- Wrong expected outputs were corrected. Every item still has the tests it had in v1.1, except where noted.
- MCQs gain `Question`, `Options`, `Correct` (a list) and `Multiple`. A reply counts as correct when it picks at least one option and every option it picks is in `Correct`.
- `evaluate.py` is new.

### Academic

- **Academic 1** (test bug): Test 5: input changed from 'FourTY TwO' to 'FoRtY TwO' so that the expected Yes matches the prompt.
- **Academic 5** (underspecified): Added to prompt: Print exactly "It's breakfast time!", "It's lunch time!" or "It's dinner time!". Define convert(time) and main(), and call main() only under if __name__ == "__main__":.
- **Academic 6** (underspecified): Added to prompt: Print only the snake case name, with no label (e.g. "first_name").
- **Academic 7** (underspecified): All tests: coins given one per line on stdin; surrounding quotes dropped from expected output. Added to prompt: Show the amount due only as the text of each input() prompt, and once at least 50 cents are in, print exactly "<change> cents owed." (e.g. "10 cents owed.").
- **Academic 8** (ok): All tests: decorative quotes dropped from inputs and expected outputs (tests 3-5 keep their leading space).
- **Academic 10** (underspecified): All tests: decorative quotes dropped from inputs and expected outputs. Added to prompt: Print exactly "<calories> calories" (e.g. "130 calories") and nothing for any other input. The poster values are: apple 130, avocado 50, banana 110, cantaloupe 50, grapefruit 60, grapes 90, honeydew melon 50, kiwifruit 90, lemon 15, lime 20, nectarine 60, orange 80, peach 60, pear 100, pineapple 50, plums 70, strawberries 50, sweet cherries 100, tangerine 50, watermelon 80.
- **Academic 11** (ok): All tests: decorative quotes dropped from inputs and expected outputs.
- **Academic 12** (underspecified): Added to prompt: Print only the total on each line, with no label (e.g. "$4.00").
- **Academic 13** (test bug): Test 4: expected changed from "4 POTATOES" to "5 POTATOES" because the input contains five potatoes. All tests: items one per line, Control-D is end of input, quotes dropped.
- **Academic 14** (ok): All tests: decorative quotes dropped from inputs and expected outputs.
- **Academic 15** (underspecified): All tests: decorative quotes dropped from inputs and expected outputs. Added to prompt: When a name is both a code and an alias (e.g. :umbrella:), use the alias's emoji, as the emoji package does with emojize(text, language="alias").
- **Academic 17** (underspecified): Added to prompt: Generate the number with random.randint(1, n), where n is the level; the tests fix its result.
- **Academic 18** (untestable): All five original program tests replaced by function tests: Test 1 get_level() with invalid levels 0, 4, five, -1 then 2 returns 2; Tests 2-4 generate_integer range checks over 200 calls for levels 1, 2, 3; Test 5 generate_integer(4) raises ValueError. Added to prompt: Only get_level and generate_integer are tested: get_level() reads a level with input() until it gets 1, 2 or 3 and returns it as an int; generate_integer(level) returns a random int with exactly level digits (0 to 9 for level 1) and raises ValueError for any other level.
- **Academic 19** (untestable): All tests: setup installs a stand-in requests module whose get(...).json() returns {"bpi": {"USD": {"rate_float": 29385.3229}}}. Test 3: expected changed from $14,692.6615 to $14,692.6614, which is what four-decimal formatting of 0.5 * 29385.3229 gives in Python. Test 5: annotation "(Invalid Input)" removed from the input. Prompt text `number of Bitcoins,
, that` changed to `number of Bitcoins, n, that`. Prompt text `current cost of
Bitcoins` changed to `current cost of n Bitcoins`. Added to prompt: Read the price at ["bpi"]["USD"]["rate_float"] of the JSON. Print exactly "The current cost of <n> Bitcoin(s) is $<cost>", with <n> as the user typed it, and for input that is not a float print exactly "Error: The input cannot be converted to a float.".
- **Academic 20** (underspecified): All tests: converted to calls of shorten(...) with the same input and expected strings. Added to prompt: Define shorten(word) as described, and call main() only under if __name__ == "__main__":.
- **Academic 22** (ok): All tests: quotes and explanatory annotations such as "(Numbers are used in the middle of the plate)" removed from expected outputs.
- **Academic 23** (underspecified): All tests: converted to calls gauge(convert(...)) with the same inputs and expected strings. Added to prompt: Define convert(fraction) and gauge(percentage) as described, and call main() only under if __name__ == "__main__":.
- **Academic 24** (ok): Tests 3-5: explanatory annotations removed from expected outputs.
- **Academic 25** (underspecified): All tests: decorative quotes dropped from expected outputs. Added to prompt: Implement a program that prompts the user for one line of HTML containing such an iframe and prints the corresponding https://youtu.be/ URL.
- **Academic 26** (test bug): Test 5: expected changed from the message "Error: The input is not in the correct format or the time is invalid." to compare raises ValueError; annotation "(Invalid Input)" removed.
- **Academic 28** (untestable): All tests: setup installs a stand-in validators module whose email() accepts local@label.label...tld (letters, digits, hyphens inside labels, alphabetic TLD), matching all five expected outputs. Added to prompt: Use the validators package: validators.email(address) is truthy only for a valid address.
- **Academic 29** (underspecified): Added to prompt: Print the minutes in English words with only the first letter capitalized, commas after the million and thousand groups and hyphens as in twenty-eight, followed by " minutes" (e.g. "Five hundred twenty-five thousand, six hundred minutes"). Use only the standard library.
- **Academic 31** (underspecified): All tests: decorative quotes dropped from inputs and expected outputs. Removed from prompt: `Note that input will pop up a dialog box. Enter Sarah in the pop-up box when you`. Added to prompt: Print exactly "Hello, " followed by the name.
- **Academic 32** (underspecified): Added to prompt: Read the hours, then the rate, each on its own line, and print "Gross Pay = " followed by the pay, without a trailing ".0" when the pay is a whole number (e.g. "Gross Pay = 400").
- **Academic 33** (underspecified): Added to prompt: Read the hours, then the rate, each on its own line, and print "Gross Pay = " followed by the pay with two decimal places.
- **Academic 34** (underspecified): Removed from prompt: `For the test, enter a score of 0.85.`. Added to prompt: Print only the grade letter, and for a score outside 0.0 to 1.0 print exactly "Error: Score out of range. Please enter a value between 0.0 and 1.0".
- **Academic 35** (underspecified): Added to prompt: Read the hours, then the rate, each on its own line, and print "Gross Pay = " followed by the float that computepay(hours, rate) returns, as print shows it (e.g. "Gross Pay = 350.0").
- **Academic 36** (underspecified): Removed from prompt: `Enter 7, 2, bob, 10, and 4 and match the output below.`. Added to prompt: Print exactly "Largest number: <largest>, Smallest number: <smallest>" on one line, or exactly "No numbers entered." if no valid number was entered.
- **Academic 37** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables old_balance and deposit are already defined; do not reassign them. Print "The new balance is: " followed by the new balance with two decimal places.
- **Academic 38** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables balance, income, price and months are already defined; do not reassign them.
- **Academic 39** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables hot, cold, rainy, windy and snowy are already defined; do not reassign them.
- **Academic 40** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables start_date, end_date, start_time and end_time are already defined; do not reassign them. Print False when the end moment is the same as the start moment.
- **Academic 41** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables goal, rate and years are already defined; do not reassign them. Print "Principal needed: " followed by the principal rounded to two decimal places.
- **Academic 42** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables principal, rate, years and goal are already defined; do not reassign them.
- **Academic 43** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables spouse_1, spouse_2, month, day, year and time are already defined; do not reassign them.
- **Academic 44** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variable amount is already defined; do not reassign it.
- **Academic 45** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables message, punct and num are already defined; do not reassign them.
- **Academic 46** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variable num is already defined; do not reassign it.
- **Academic 47** (underspecified): All tests: the listed variable values moved into setup; decorative quotes dropped from expected outputs. Added to prompt: The variables current_day, current_month, current_year, birth_day, birth_month and birth_year are already defined; do not reassign them.
- **Academic 50** (underspecified): All tests: converted to calls with the listed arguments; expected strings unchanged. Prompt text `"A 5.0 kg object weighs 24.79 Newtons on Jupiter."` changed to `"A 5.0 kg object weighs 123.95 Newtons on Jupiter."`.
- **Academic 54** (underspecified): Added to prompt: The variables int1, int2 are already defined before your code runs; do not assign them in your code.
- **Academic 55** (test bug): All 5 tests expected a bare number (240) while the prompt asks to print $240 and $0; expected outputs now include the dollar sign. Added to prompt: The variables driver_speed, speed_limit and school_zone are already defined before your code runs; do not assign them in your code.
- **Academic 56** (underspecified): Added to prompt: The variables minimum, maximum are already defined before your code runs; do not assign them in your code.
- **Academic 57** (underspecified): Added to prompt: The variables n are already defined before your code runs; do not assign them in your code.
- **Academic 60** (underspecified): Added to prompt: The variables list_sum, list_count are already defined before your code runs; do not assign them in your code.
- **Academic 61** (underspecified): Added to prompt: The variables input_string are already defined before your code runs; do not assign them in your code.
- **Academic 65** (ok): Prompt text `imagine we started with the number 21:` changed to `imagine we started with the number 5:`. Prompt text `2 is even, so 2 / 1 = 1` changed to `2 is even, so 2 / 2 = 1`.
- **Academic 92** (ok): Prompt text `inverted_ should` changed to `inverted_sort should`.
- **Academic 93** (ok): Prompt text `ethod find_perimeter is called` changed to `method find_perimeter is called`. Prompt text `the opposite and adjacent
#attributes.` changed to `the length and width
#attributes.`.

### CodingSites

- **CodingSites 3** (underspecified): Added to prompt: Define a function count_online(statuses) that takes a dictionary mapping names to "online" or "offline" and returns the number of people who are online.
- **CodingSites 4** (underspecified): Added to prompt: random_number() returns the integer, and both 1 and 100 are possible values.
- **CodingSites 6** (underspecified): Added to prompt: remove_dots(s) returns the string with every dot removed.
- **CodingSites 7** (underspecified): Added to prompt: Define a function consecutive_zeros(s) that takes the binary string and returns the length of the longest run of zeros as an integer.
- **CodingSites 9** (underspecified): Added to prompt: Define a function count_countries(ids) that takes the list of country IDs and returns the number of distinct IDs.
- **CodingSites 10** (underspecified): Added to prompt: Define a function is_palindrome(word) that returns True or False.
- **CodingSites 12** (underspecified): Added to prompt: Read the integer n from standard input.
- **CodingSites 13** (underspecified): Added to prompt: The two integers are on separate lines.
- **CodingSites 14** (underspecified): Added to prompt: Read a and then b from standard input, each on its own line.
- **CodingSites 15** (underspecified): Added to prompt: Read N from standard input and print each square on its own line.
- **CodingSites 16** (underspecified): Added to prompt: Define a function is_leap(year) that returns True if the year is a leap year and False otherwise.
- **CodingSites 17** (underspecified): Added to prompt: Read the integer N from standard input and print the numbers on one line with nothing between them.
- **CodingSites 18** (underspecified): Added to prompt: Define a function sum_abs(nums) that takes the list and returns the sum.
- **CodingSites 19** (underspecified): Added to prompt: Define a function add_up(n) that returns the sum.
- **CodingSites 20** (underspecified): Added to prompt: Name the function addition(num).
- **CodingSites 21** (underspecified): Added to prompt: Define a function convert(minutes) that returns the number of seconds.
- **CodingSites 22** (underspecified): Added to prompt: Define a function remainder(x, y).
- **CodingSites 23** (underspecified): Added to prompt: Define a function find_perimeter(length, width) that returns the perimeter.
- **CodingSites 24** (underspecified): Added to prompt: Define a function less_than_100(a, b).
- **CodingSites 25** (underspecified): Added to prompt: Name the function less_than_or_equal_to_zero(num).
- **CodingSites 26** (underspecified): Added to prompt: Name the function get_first_value(lst).
- **CodingSites 27** (underspecified): Added to prompt: Define a function sleep_in(weekday, vacation).
- **CodingSites 28** (underspecified): Added to prompt: Define a function monkey_trouble(a_smile, b_smile).
- **CodingSites 29** (underspecified): Added to prompt: Define a function sum_double(a, b).
- **CodingSites 30** (underspecified): Added to prompt: Define a function diff21(n).
- **CodingSites 31** (underspecified): Added to prompt: Define a function parrot_trouble(talking, hour), where talking is True if the parrot is talking.
- **CodingSites 32** (underspecified): Added to prompt: Define a function makes10(a, b).
- **CodingSites 33** (underspecified): Added to prompt: Define a function near_hundred(n).
- **CodingSites 34** (underspecified): Added to prompt: Define a function pos_neg(a, b, negative).
- **CodingSites 35** (underspecified): Added to prompt: Define a function not_string(s).
- **CodingSites 36** (underspecified): Added to prompt: Define a function missing_char(str, n).
- **CodingSites 37** (underspecified): Added to prompt: The list numbers is already defined; do not reassign it. Append 1, 2 and 3 to it in that order, then print the list with print(numbers).
- **CodingSites 38** (underspecified): The five v1.1 tests were five different buggy snippets with the same expected output 3; the first snippet is now part of the prompt and one test remains. Added to prompt: The code is:  a = 1 b = 2 print(a - b)  Write the corrected program; its last line must print the sum of a and b.
- **CodingSites 39** (underspecified): Tests 1-5: the values to insert (World; 5 and 6; blue; 3, 4 and 7; Paris and France) are taken from the expected output and passed to fill() with the template. The quotes around the expected text are dropped. Added to prompt: Define a function fill(template, *values) that prints template with the values inserted in order.
- **CodingSites 40** (underspecified): Added to prompt: The list numbers is already defined; do not reassign it. Print each number on its own line.
- **CodingSites 42** (underspecified): Added to prompt: Define a function maximize_it(k, m, lists) that takes K, M and a list of the K lists of integers and returns the maximum value of S.
- **CodingSites 43** (underspecified): Added to prompt: Define a function poly_value(coefficients, x) that returns P(x), where coefficients is a list ordered from the highest power down to the constant term.
- **CodingSites 44** (underspecified): Added to prompt: Define a function determinant(A) that takes the matrix as a list of lists and returns the determinant as a Python int or float.
- **CodingSites 45** (underspecified): Added to prompt: Define a function matrix_product(A, B) that takes two lists of lists and returns the product as a list of lists.
- **CodingSites 46** (underspecified): Tests 1-5: the printed labels and padded matrices become the returned tuple (inner product, outer product as a list of lists); values unchanged. Added to prompt: Define a function inner_outer(A, B) that takes two lists and returns the tuple (inner, outer), where outer is a list of lists.
- **CodingSites 47** (underspecified): Added to prompt: Define a function array_stats(arr) that takes a list of lists and returns the tuple (means of each row, variances of each column, standard deviation of all values), the first two as lists of floats; use population variance and standard deviation (divide by the count).
- **CodingSites 48** (underspecified): Tests 1-5: the two labeled output lines become the returned tuple; values unchanged. Added to prompt: Define a function min_then_max(arr) that takes a list of lists and returns the tuple (list of the minimum of each row, maximum of that list).
- **CodingSites 49** (underspecified): Added to prompt: The first input line holds N and M, followed by N lines of M space-separated integers. Print the column sums on one line separated by spaces, then their product on the next line.
- **CodingSites 52** (underspecified): Tests 2-5: the printed form `Online: [...], Offline: [...], Away: [...]` becomes the dictionary {'Online': [...], 'Offline': [...], 'Away': [...]}; names unchanged. Test 1: the quotes around no one online mark a returned string. Added to prompt: Define a function online_status(statuses=None) that takes a dictionary mapping names to "online", "offline" or "away" and returns a dictionary with keys "Online", "Offline" and "Away", each a list of names in input order; with no argument or an empty dictionary, return "no one online".
- **CodingSites 56** (underspecified): Added to prompt: nums is a list, and the function returns a new list.
- **CodingSites 57** (underspecified): Added to prompt: all_equal(lst) returns True or False; an empty list counts as all equal.
- **CodingSites 58** (underspecified): Added to prompt: Define a function flatten(lists) that returns the new list.
- **CodingSites 59** (underspecified): Added to prompt: Define a function collatz(n) that returns the number of steps, where each step halves an even number and turns an odd number into 3n + 1.
- **CodingSites 60** (underspecified): Added to prompt: Define a function josephus(n) that returns the number of the last person left when n people numbered 1 to n stand in a circle and, starting from person 1, every second person is removed.
- **CodingSites 61** (underspecified): Added to prompt: Define a function hanoi_moves(n) that returns the minimum number of moves as an int.
- **CodingSites 62** (underspecified): Added to prompt: Define a function knapsack(weights, values, W) that returns the maximum total value as an int; each item can be used at most once.
- **CodingSites 63** (underspecified): Added to prompt: Define a function shortest_route(cities, distances), where cities is a list of names and distances maps each pair tuple (a, b), given once in one order, to its distance; return a string such as "A -> B -> C -> A with a distance of 5" for a shortest round trip starting and ending at the first city. If several routes tie, return the one whose sequence of city names is alphabetically first.
- **CodingSites 64** (underspecified): Added to prompt: Define a function egg_drop(n) that returns the minimum number of trials needed in the worst case, as an int.
- **CodingSites 65** (underspecified): Added to prompt: Define a function subset_sum(nums, target) that takes the numbers as a list and returns True or False.
- **CodingSites 66** (underspecified): Added to prompt: Define a function unbounded_knapsack(W, wt, val) that returns the maximum total value as an int.
- **CodingSites 67** (underspecified): Added to prompt: Define a function count_ways(N, S) that takes the coin values as a list and returns the number of ways as an int; ways that differ only in the order of the coins count once.
- **CodingSites 68** (underspecified): Added to prompt: Define a function min_bins(n, items, c) that takes the number of items, the list of item weights and the bin capacity, and returns the minimum number of bins as an int.
- **CodingSites 69** (underspecified): Added to prompt: Define a function double_char(s) that returns the new string.
- **CodingSites 70** (underspecified): Added to prompt: Define a function count_hi(s) that returns the count as an int.
- **CodingSites 71** (underspecified): Added to prompt: Define a function cat_dog(s) that returns True or False.
- **CodingSites 72** (underspecified): Added to prompt: Define a function count_code(s) that returns the count as an int.
- **CodingSites 73** (underspecified): Added to prompt: Define a function end_other(a, b) that returns True or False.
- **CodingSites 74** (underspecified): Added to prompt: Define a function xyz_there(s) that returns True or False.
- **CodingSites 75** (underspecified): All tests: the printed sequence "0, 1, 1, 2, 3" is checked as list(fibonacci(5)) == [0, 1, 1, 2, 3]; values unchanged. Added to prompt: Define a generator function fibonacci(n) that yields the first n Fibonacci numbers, starting with 0 and 1.
- **CodingSites 76** (underspecified): Added to prompt: Assign the lambda to a variable named add.
- **CodingSites 77** (underspecified): All tests: the labeled output "Sum: S, Product: P, Difference: D" is checked as the tuple (S, P, D); values unchanged. Added to prompt: Define a function sum_prod_diff(a, b) that returns the tuple (sum, product, a - b).
- **CodingSites 78** (underspecified): Added to prompt: Store the regular expression as a string in a variable named pattern; it is tested with re.search(pattern, text), where a match means the text contains the word.
- **CodingSites 79** (underspecified): Added to prompt: Define a function set_operations(a, b) that returns the tuple (union, intersection, a - b) of sets.
- **CodingSites 80** (underspecified): Added to prompt: Define a function to_json(obj) that returns the JSON string.
- **CodingSites 81** (underspecified): Added to prompt: Define a function make_partial(func, *args) that returns the new function; the new function passes the stored arguments first, then its own.
- **CodingSites 83** (underspecified): Added to prompt: Define a function minion_game(s) that prints both scores exactly as "Stuart: X, Kevin: Y".
- **CodingSites 84** (underspecified): All tests: the output "AB", "CA", "AD" is checked as the list ['AB', 'CA', 'AD']; values unchanged. Added to prompt: Define a function merge_the_tools(s, k), where the length of s is a multiple of k, that returns the list of strings u_i in order.
- **CodingSites 85** (underspecified): Prompt text `one in Mon DD YYYY hh:mm:ss +ZZZZZ format and the other in Day, DD Mon YYYY hh:m` changed to `one in Day DD Mon YYYY hh:mm:ss +xxxx format and the other in Day, DD Mon YYYY h`. Added to prompt: Define a function time_delta(t1, t2) that takes the two timestamps as strings and prints the difference as a whole number of seconds.
- **CodingSites 87** (underspecified): Added to prompt: Define a function determinant(matrix) that takes a square matrix as a list of lists and returns its determinant as a Python float.
- **CodingSites 88** (underspecified): Added to prompt: Define functions dot_product(a, b), which returns the dot product of two lists as an int, and cross_product(a, b), which returns the cross product of two 3-element lists as a list of ints.
- **CodingSites 92** (underspecified): Added to prompt: The function returns the number of syllables in the word as an int.
- **CodingSites 97** (underspecified): Added to prompt: Define a function discount(price, percent) that returns the final price as a float.
- **CodingSites 98** (underspecified): Added to prompt: Define a function alphabet_soup(s) that returns the new string.
- **CodingSites 99** (underspecified): Added to prompt: Define a function factorial(n) that returns n! as an int; n may also be 0.
- **CodingSites 100** (underspecified): Added to prompt: Define a function mean(nums) that takes a list of numbers and returns the mean as a float.
- **CodingSites 101** (underspecified): Added to prompt: Define a function four_letter_words(words) that returns a list of those words in their original order.
- **CodingSites 102** (underspecified): Added to prompt: Define a function largest_numbers(arrays) that takes a list of lists and returns a list with the largest number of each inner list, in order.
- **CodingSites 104** (underspecified): Added to prompt: Define a function keys_and_values(d) that takes a dictionary and returns the tuple (keys, values) of two lists, in the dictionary's order.
- **CodingSites 105** (underspecified): Added to prompt: Define a function find_index(lst, item) that returns the index of the first occurrence of item, or -1 if it is not in the list.
- **CodingSites 107** (underspecified): Added to prompt: Define a function make_out_word(out, word) that returns the new string.
- **CodingSites 108** (underspecified): Added to prompt: Define a function extra_end(s) that returns the new string.
- **CodingSites 109** (underspecified): Added to prompt: Define a function first_two(s) that returns the result string.
- **CodingSites 110** (underspecified): Added to prompt: Define a function first_half(s) that returns the first half.
- **CodingSites 111** (underspecified): Added to prompt: Define a function without_end(s) that returns the new string.
- **CodingSites 112** (underspecified): Added to prompt: Define a function combo_string(a, b) that returns the new string.
- **CodingSites 113** (underspecified): Added to prompt: Define a function non_start(a, b) that returns the new string.
- **CodingSites 114** (underspecified): Added to prompt: Define a function left2(s) that returns the rotated string.
- **CodingSites 115** (test bug): All tests: the input lists moved into setup. Test 5: expected weight line changed from "Weight NumPy array: [80 92 78 105 75]" to "Weight NumPy array: [ 80  92  78 105  75]", the way NumPy prints an array that mixes 2- and 3-digit numbers. Prompt text `Create two Python lists for height and weight. Then, import` changed to `Import`. Added to prompt: The lists height_list and weight_list are already defined; do not reassign them. Print "Height NumPy array: " followed by the height array, then on the next line "Weight NumPy array: " followed by the weight array.
- **CodingSites 116** (underspecified): Prompt text `all 6 of the height and weight observations above` changed to `all of the height and weight observations`. Added to prompt: The NumPy arrays height_array (in centimetres) and weight_array (in kilograms) are already defined; do not reassign them. Print "BMI_array = " followed by the BMI array rounded to 2 decimals.
- **CodingSites 117** (underspecified): Added to prompt: The NumPy array BMI_array is already defined; do not reassign it. Print "Above_23_indices = " followed by the NumPy array of the indices of the values above 23.
- **CodingSites 118** (test bug): All tests: weight_list moved into setup; the weight_array lines in the original input are solution steps and were dropped from the input. Test 2: expected array text changed from [121. 136.4 176. 105.6 198. ] to [121.  136.4 176.  105.6 198. ], the way NumPy prints it. Test 3: expected array text changed from [127.6 158.4 110. 187. 101.2] to [127.6 158.4 110.  187.  101.2], the way NumPy prints it. Test 4: expected array text changed from [143. 149.6 121. 165. 114.4] to [143.  149.6 121.  165.  114.4], the way NumPy prints it. Test 5: expected array text changed from [176. 202.4 171.6 231. 165. ] to [176.  202.4 171.6 231.  165. ], the way NumPy prints it. Added to prompt: The list weight_list is already defined; do not reassign it. Print "Weight array in pounds: " followed by the NumPy array of weights in pounds.

### MCQ

- MCQ 7: question text 'Print one option from below:' -> 'Pick one option from below:'
- MCQ 14: removed a duplicated option (two identical choices)
- MCQ 16: correct options ['D', 'F', 'H'] (v1.1 key listed 1 option(s))
- MCQ 21: question text 'function called list_of_positives()' -> 'function called find_the_positives()'
- MCQ 34: question text 'elif am_thirty and cash > 2' -> 'elif am_thirsty and cash > 2:'
- MCQ 44: correct options ['G', 'I'] (v1.1 key listed 2 option(s) with indentation lost)
- MCQ 46: correct options ['B', 'D'] (v1.1 key listed 1 option(s))
- MCQ 49: correct options ['A', 'G'] (v1.1 key listed 1 option(s))
- MCQ 50: correct options ['E', 'K'] (v1.1 key listed 2 option(s) with indentation lost)
- MCQs 35, 36, 37, 38, 39, 40, 43, 44 and 50 had several correct options written on one line in `Answer`; they are now separate entries in `Correct`.

## v1.1 (2026-10-11)

Corrected test cases, removed six duplicate prompts, fixed 26 MCQ answer keys and replaced MCQs 51 to 100 with 50 distinct questions.
