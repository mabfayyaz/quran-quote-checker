Build Log:
Goal: a script that returns the 5 closest verses for an English quote, plus 10 test cases.


Day1: set up Python, Git, VS Code, repo.
Day2: download the arabic and english .txt file from Tanzil. Create a pdFrame and run it.
Day 3: Interesting day for debugging. Created a search.py with rapid fuzz module. It was still very bad results but it was later found that the only error was "token_sort_ratio" vs "token_set_ratio". Sort one sorts the text and then compare so loses a short verse against long ones. Set one search the two text so works on short strings against long one.
Day 4: Interesting results and I thought it would have been straightforward with good results but from coding perspective its simply rapidfuzz where it is matching words/sentences to corpus. These words match to much more than one verse since words are repeating. It is matching "words" and not "meaning"- this is where gap in research is. 

Keep this initial idea or project for later research. 

Day 1: Just embedding model which will look at context for similarity rather than words
Day 2: Interesting use of sentence transformer for semantic search instead of simple word similarity.
Day 3: Very beautiful transition from word similarity to embedding meaning, gets joint score and output score. Gives Verdict, Wording, Score, Claimed and Best Match
Day 4: Good results with paraphrase or exact but terrible with fabricated. For obvious reason becasue model is trying to find the best match. 


Day 1: Match the results off the Eval Charts to see the cut off value. Since the metrics closely match there is no right answer for it (yet).
Day 2: Coverage and Gap signals by elimination of common words and combining similar words
Day 3: Combination of two score and coverage to catch FAKES 

Best with score alone:      score < 0.58  ->  4/10 fakes caught, 40/40 real kept
Best with score + coverage: score < 0.40 or coverage < 0.55  ->  10/10 fakes caught, 39/40 real kept