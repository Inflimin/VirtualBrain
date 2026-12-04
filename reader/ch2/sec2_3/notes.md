# Notes, Section 2.3 "Filling In a Path" (K = 3), skill 104 version

## Plain explanation (Feynman Technique step 1)
We have a path as a list of dots. We want more dots between them without changing the old ones. The midpoint of two dots
must be the straight average plus a random shift, because the average alone makes both halves too small (variance dt/4 instead of dt/2)
and equal to each other, and a fresh draw ignores the dot on the right. The shift must have variance dt/4 so that each half has dt/2.
With that size the two halves are also uncorrelated, hence independent (jointly normal, property D).

## Gaps and caveats
* Joint normality of the two halves (half of dW plus or minus Y): used as Chapter 1 used it for increments (1.9.6 says the increments of BM are jointly normal); stated, not proved. 1.9.7 is cited to say why "jointly" matters.
* Independence from the other increments of the path is said in one sentence (different pieces), not worked out. The lecture does not do it either.
* The code checks only test our algebra, not the definition (said in the text).
* No slip found on L2 pp 3 to 6; nothing said about the notes.

## Subsections (labels sec:2.3.1 to sec:2.3.6)
1 What we want between two dots (grid, midpoint time, the three conditions restated, running example T=1, L=4, seed 3)
2 Two guesses that fail (average: variance dt/4, halves equal; fresh draw: right half variance 3dt/2; quoted doubt)
3 The average and a shift of the right size (v = dt/4, Y = (1/2) sqrt(dt) eta)
4 The two halves do not depend on one another (E[(dW/2 - Y)(dW/2 + Y)] = dt/4 - dt/4 = 0; quoted doubt)
5 How the computer does it (formula, loop listing, repeated refinement, checks of variances and of E[W(3/8)W(5/8)])
6 Any point between two dots (the lecture's exercise, worked: alpha; v = alpha(1-alpha)dt)
Bridge to 2.4 (zoom), 2.5, 2.6. Summary box.

Notation: midpoint time written \bar t_i and its value \bar W_i (lecture: t_{i+1/2}), so inline symbols stay single names. The fresh sample is eta_i (the lecture reuses xi_i; eta avoids a clash with the xi_i that built the old step).

## Figures (black ink, PNG dpi 200 + PDF, figs/)
s23_a: coarse path (seed 3, L=4), filled dots, open circles = averages on the chords.
s23_b: same path after one refinement: arrows = shifts, squares = new dots.
s23_c: same path at 4, 32 and 512 steps (refinement repeated with the same generator, continuing after the listing's draws; figs.py).
Code: code/figs.py. The path in the figures is the same as in listing 1 (checked: figs.py prints the same two lists).

## Listings in the section and their printed output (all run; copies in code/)
1. l1.py (seed 3): [0, 1.02, -0.257, -0.048, -0.332] and the 9 refined numbers [0, 0.397, 1.02, 0.328, -0.257, -0.658, -0.048, -0.248, -0.332]
2. l2.py (seed 5, n=200000): average only 0.063 0.063 0.0627 (expected 0.0625); with shift 0.125 0.125 0.0004 (expected 0.125 0.125 0)
3. l4.py (seed 2, n=200000): 0.376 0.625 0.376 (expected 3/8, 5/8, min = 3/8)
4. l3.py (seed 12, n=200000): alpha 0.5: 0.124 0.126 -0.0001; alpha 0.3: 0.075 0.175 0.0003 (expected 0.125 0.125 0; 0.075 0.175 0)
Text listings were extracted from section.tex and run: output identical to the quoted blocks.

Other numbers in the text (nums.py, and an unrounded rerun of the loop): averages 0.51, 0.3815, -0.1525 (-0.153), -0.19; shifts -0.113, -0.054, -0.505, -0.058;
0.5*sqrt(0.25) = 0.25; 0.505/0.25 = 2.02 ("twice"); 3dt/2 = 0.375 is three times dt/2 = 0.125; 0.3*0.25 = 0.075, 0.7*0.25 = 0.175.
Figure caption numbers 4, 32, 512 steps: from figs.py levels.

## Judgment calls
* Two guesses (average, fresh draw) are in 2.3.2; the lecture shows only the average. The fresh draw is the natural student doubt.
* Alpha exercise is built in as 2.3.6 with the independence calculation (cross term has mean zero) and a code check.
* The sampling check "-0.0001" is printed with 4 decimals so no "-0.000" appears; text says "up to the size of the sampling error".
* "Conditional law" is stated as: with the two ends given, the midpoint is the average plus a normal shift of variance dt/4. I do not claim it is the only choice, only that the construction satisfies the three conditions (and has the law of a path drawn directly with step dt/2).
* Numbers in running text written in words or as plain numbers (0.25, "one half of \Delta t") so that no inline relation is needed; inline_check.py: FLAGGED 0.
* No dashes, no template boxes, one mainconcept box.

## Voicecheck (final run on section.tex; counts include listings and displays, so "and" and "The" counts are inflated)
See vc.txt (copied here):
2682 words, 127 sentences, 21 paragraphs

FIX  and per 1k words                                      36.91   Feynman 19    Claude 26-34
FIX  ", and the" per 1k                                     1.86   Feynman 0.4   Claude 2-6
ok   ", so the/a" per 1k                                    1.12   Feynman 1.1   Claude 8-10
FIX  "if" per 1k                                            2.61   Feynman 6.7   Claude ~1
FIX  in fact / the fact that per 1k                         0.00   Feynman 1.4   Claude 0
FIX  of course / really / quite / perhaps per 1k            0.75   Feynman 3.5   Claude ~0.1
FIX  simple/complicated/difficult/interesting per 1k        0.00   Feynman 3.7   Claude ~0
FIX  will / shall per 1k                                    2.61   Feynman 6     Claude ~0.6
FIX  "our" per 1k                                           0.75   Feynman 2.6   Claude 0.2
FIX  contractions per 1k                                    0.00   Feynman 1.0   Claude 0
FIX  average word length (letters)                          4.05   Feynman 4.5   Claude 4.0-4.3
FIX  passive % of sentences                                 9.45   Feynman 21    Claude 6-16
FIX  "The" opens % of sentences                            25.98   Feynman 10    Claude 14-24
FIX  sentence picks up last one (tail-to-head %)           16.67   Feynman 35    Claude 9-25
ok   sentence length spread (SD, words)                    14.73   Feynman 12.3  Claude 7-10
ok   sentences over 40 words %                             12.60   Feynman 9     Claude 0.3-3
FIX  sentences of 8 words or fewer %                       18.90   Feynman 11    Claude 15-26
ok   semicolon antithesis "not X; it is Y" %                0.00   Feynman 0.2   Claude 3.5
ok   label closers ("That is X.") per 1k                    0.00   Feynman 0.05  Claude 1.4
FIX  personified rules (says/asks for/knows/has no idea) per 1k   1.12   Feynman 0.2   Claude 1-3
FIX  dashes per 1k                                          0.00   Feynman 4.4   Claude 0 unless told
ok   questions % of sentences                               5.51   Feynman 9     Claude 2-5

16 of 22 measures are off. Short texts (<500 words) are noisy: treat rates as hints.
