Build Log:
Goal: a script that returns the 5 closest verses for an English quote, plus 10 test cases.


Day1: set up Python, Git, VS Code, repo.
Day2: download the arabic and english .txt file from Tanzil. Create a pdFrame and run it.
Day 3: Interesting day for debugging. Created a search.py with rapid fuzz module. It was still very bad results but it was later found that the only error was "token_sort_ratio" vs "token_set_ratio". Sort one sorts the text and then compare so loses a short verse against long ones. Set one search the two text so works on short strings against long one.
