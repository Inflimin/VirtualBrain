# Notes, Section 2.2 "Discretizing a Path" (K = 2, fresh, skill 104)

## Plain explanation (Feynman Technique, step 1)
The computer cannot hold a function of time, only a list. So we look at the path only at equally spaced times t_i = i dt and ask which random numbers W_i = W(t_i) have the right law. Drawing each W_i alone from N(0,t_i) is wrong, because the definition is a statement about increments (C2 and C3), and two separate draws share nothing. The definition tells us how to draw movements: W_{i+1} = W_i + dW_i, with dW_i ~ sqrt(dt) N(0,1) (second form of C2 with a stretch of length dt), independent (C3, stretches touch but do not overlap), W_0 = 0 (C1). Then the loop. The result is a sample of the path at the dots, with exactly the right law there, whatever L is, but nothing is known between the dots.

## Gaps and wrong ideas (step 2)
1. "Each W(t_i) is N(0,t_i), so draw them separately." Treated in 2.2.2 with a figure, the variance of the increment (1.001 instead of 0.001) and the product average (0 instead of min(s,t)).
2. "Why sqrt(dt), not dt as in Euler?" Treated in 2.2.3 by the variance of W_L: L dt^2 = T dt, L, or L dt = T.
3. "The steps are independent, so the dots are independent." No: W_{i+1} contains W_i (said in 2.2.3).
4. "Not exact" could be read as "approximate with an error that shrinks with dt" (as Euler). Answered in 2.2.5: at the dots the law is exact for every L; what is missing is the path between the dots.
5. Honest caveat: C3 in 2.1 is written for two increments; for L increments we take mutual independence (said in 2.2.3).
6. Honest caveat in 2.2.5: the computer check tests our arithmetic, not the definition (same wording spirit as 2.1).

## Beat table (rows = paragraphs, short)
| Subsection | Reader knows | Point | Why next |
|---|---|---|---|
| open | definition by C1..C3, no formula for W(t) | doubt: what does the computer do | must find a recipe |
| 2.2.1 | nothing finite yet | ruler: dt = T/L, t_i, W_i, W_0 = 0; running example T=1, L=10 and 1000 | what are the other W_i? |
| 2.2.2 | W(t)~N(0,t), property B | first try fails (cloud, Var 1.001, product 0) | shows we must draw movements |
| 2.2.3 | failure | W_{i+1}=W_i+dW_i, dW_i = sqrt(dt) xi_i from C2 second form, C3 independence, C1; W_i ~ N(0,t_i) by C; why sqrt | the recipe is complete |
| 2.2.4 | the recipe | loop in Python, seed 5, L=10, printed table, figure | what have we got? |
| 2.2.5 | the path of 11 dots | not exact: sampled; L=1000 path and its 11 dots miss the maximum; exact in law at dots (C), listing 3; wrong recipe 0.002 | bridge: we may want more dots: Section 2.3 |

## Judgment calls
* Lecture pseudo code (steps 1 to 6) is given as the prose recipe plus the Python loop, not as a numbered list, to keep the voice.
* Running example: T = 1 (as in 2.1), one path with L = 10 (seed 5, figure c) and one with L = 1000 (seed 8, figure d). The two paths are different on purpose (said in the text only implicitly: "the loop is the same"); the dots of figure d are every hundredth value of the fine path.
* The wrong recipe is put in the section (2.2.2) before the right one, as the doubt a student would have; it is not in the lecture. Listing 3 also checks it.
* The lecture slip check: nothing wrong on L2 pp 2 to 3 for this section (W_{i+1} = W_i + sqrt(dt) xi_i, loop i = 0 to L-1). I wrote the loop range correctly as 0 <= i <= L-1.
* No Brownian "fill in" material (L2 p3 bottom, "Filling in a Brownian path") is used beyond the bridge; it belongs to 2.3.
* Labels referenced from other sections (futurelabel in preview): sec:2.1, sec:2.1.2 (three conditions), sec:2.1.3 (one moment), sec:2.1.4 (two moments), fig:2.1.a, sec:2.3, sec:2.5. These match the fresh 2.1 labels. Chapter 1 labels used: sec:1.2, 1.8, 1.8.6, 1.9.4, 1.9.5.
* Taught here: np.random.default_rng(seed), rng.standard_normal(), lists and append, loops, np.sqrt, np.sum, max, a list comprehension with range(0, L+1, 100) (the step 100 is said in a comment), arrays of n paths at once (comment).

## Every number and the code that checked it
Listings are in code/listing1.py to listing3.py (extracted from section.tex and run; outputs equal the printed blocks, checked by script). Figures: code/figs.py.
* sqrt(0.1) = 0.3162, sqrt(0.001) = 0.0316 (listing 1 and 2).
* Listing 1 (seed 5, L=10): table of xi_i and W_{i+1}; first step 0.3162 * (-0.802) = -0.254 (exact xi_0 = -0.80193, product -0.25359); last step -0.41 to 0.107 with xi_9 = 1.635.
* 0.501 + 0.5 = 1.001; sqrt(1.001/0.001) = 31.6 ("about thirty times").
* Var[W_L]: L dt^2 = 0.1 for L=10, T=1; L = 10; L dt = 1 (arithmetic checked in python).
* sqrt(dt)/sqrt(dt') ratio: 0.3162/0.0316 = 10 for dt ratio 100.
* Listing 2 (seed 8, L=1000): W(T) = -0.915, max of path 0.627, max of the 11 dots 0.218.
* Listing 3 (seed 11, n=100000): L=4: 0.996 and 0.499; L=1000: 1.004 and 0.497; separate draws 0.002.
* 100 * 0.001 = 0.1 (variance of coarse step).

## Figures (black, PNG dpi 200 and PDF, looked at with Read)
a the ruler; b one thousand and one dots drawn separately (wrong recipe, seed 8); c L=10 path of listing 1 with arrow dW_1; d L=1000 path with its 11 dots joined by dashed lines.

## inline_check
python3 /mnt/project-files/reader/inline_check.py section.tex gives FLAGGED 0. No dashes (grep for ---, --, em dash finds nothing).

## voicecheck output (final)
```
2241 words, 105 sentences, 22 paragraphs

ok   and per 1k words                                      25.44   Feynman 19    Claude 26-34
ok   ", and the" per 1k                                     0.45   Feynman 0.4   Claude 2-6
ok   ", so the/a" per 1k                                    1.34   Feynman 1.1   Claude 8-10
FIX  "if" per 1k                                            3.57   Feynman 6.7   Claude ~1
FIX  in fact / the fact that per 1k                         0.00   Feynman 1.4   Claude 0
FIX  of course / really / quite / perhaps per 1k            0.45   Feynman 3.5   Claude ~0.1
FIX  simple/complicated/difficult/interesting per 1k        0.00   Feynman 3.7   Claude ~0
FIX  will / shall per 1k                                    2.23   Feynman 6     Claude ~0.6
ok   "our" per 1k                                           3.12   Feynman 2.6   Claude 0.2
ok   contractions per 1k                                    0.89   Feynman 1.0   Claude 0
FIX  average word length (letters)                          4.10   Feynman 4.5   Claude 4.0-4.3
FIX  passive % of sentences                                13.33   Feynman 21    Claude 6-16
ok   "The" opens % of sentences                             5.71   Feynman 10    Claude 14-24
FIX  sentence picks up last one (tail-to-head %)           22.12   Feynman 35    Claude 9-25
ok   sentence length spread (SD, words)                    16.22   Feynman 12.3  Claude 7-10
ok   sentences over 40 words %                             11.43   Feynman 9     Claude 0.3-3
FIX  sentences of 8 words or fewer %                       22.86   Feynman 11    Claude 15-26
ok   semicolon antithesis "not X; it is Y" %                0.00   Feynman 0.2   Claude 3.5
ok   label closers ("That is X.") per 1k                    0.00   Feynman 0.05  Claude 1.4
ok   personified rules (says/asks for/knows/has no idea) per 1k   0.45   Feynman 0.2   Claude 1-3
FIX  dashes per 1k                                          0.00   Feynman 4.4   Claude 0 unless told
ok   questions % of sentences                              10.48   Feynman 9     Claude 2-5

10 of 22 measures are off. Short texts (<500 words) are noisy: treat rates as hints.
```
Remaining FIX lines are "words Claude lacks" (if, in fact, of course, passive, tail to head): not padded, per the skill. No CLAUDE WORD, no ", and the" flag, no label closer, no "not X; it is Y". 2.1 itself shows 9 FIX lines.

## Doubts
* The count of "Section~\ref{sec:2.1.3}" and "2.1.4" assumes the labels of the fresh 2.1 (sec:2.1.3 = one moment, sec:2.1.4 = two moments).
* "Chapter 1 promised the step is explained in Chapter 2" is answered here, but Section 1.1 says "a subtle point we take up in Chapter 2"; the sentence in this section says we shall see why the steps shrink slowly in Section 2.5 (the no-derivative section).
* Figure b's caption says "one thousand and one dots" (L=1000 gives 1001 values).
