# Notes, Section 2.6 Variation (fresh, skill 104)

## Feynman Technique (short)
Plain picture: walk along a path with a ruler and add the lengths of the steps. For a path with a slope the total settles; for the grain's path it never does, because in a step dt the grain moves like sqrt(dt), not like dt. The squares of the moves show the same thing: for a smooth function they add to T*dt (nothing), for Brownian motion they add to T.
Gaps: (1) the lecture says "we would expect" for the sum of squares and for the max; shown here with mean, exact variance 2*T*dt, Chebyshev (taught in 1.7.5), and for the max with continuity of the path (Wiener, from 2.1) plus numbers. (2) Why squares at all: their mean is easy; the inequality links them to the absolute sum. (3) "Variation" must be defined (sums stay bounded as dt shrinks); no sup/limit machinery. (4) Mean value theorem is plain calculus, said with a picture (ruler parallel to the chord).
Caveats stated in the text: nothing proved for each path, max to 0 taken from continuity, equal steps only. No mean-square limits, martingales, Ito used or named.

## Beat table
| subsection | reader knows | point | why next |
|---|---|---|---|
| intro | no slope (2.5) | doubt: measure distance travelled | build the sum |
| 2.6.1 distance travelled | grid, sums | variation sum; finite/infinite variation; Fig a | test on f with slope |
| 2.6.2 slope gives finite variation | mean value thm | bound T*M; sine numbers; squares go to 0 like dt | same questions for W |
| 2.6.3 same sum for W | increments sqrt(dt)Y, independent | Fig b (running path); inequality sum sq <= max*sum abs; three questions | take them in turn |
| 2.6.4 squares on average | E[dW^2]=dt | mean T; objection "small things" | need variance, so fourth moment |
| 2.6.5 fourth moment | 1.9.7 by parts | E[dW^4]=3dt^2, Jensen lower bound, code check | variance |
| 2.6.6 spread | independence 1.8, Chebyshev | Var = 2*T*dt (slip fixed), Chebyshev, code, Fig c | max |
| 2.6.7 largest step, variation | continuity | max to 0, sum abs >= S/max, table, Fig d, E|dW|=sqrt(2/pi), infinite variation, caveats, bridge to 2.7 | end |

## Judgment calls
- Lecture p10 to p13 (until "converge to 0" and the infinite variation conclusion) covered; p13 SDE part belongs to 2.7 (bridge only).
- Running path: T=1, default_rng(11), finest grid 2^14 steps, coarser grids keep every k-th point (justified by increments adding, 2.3).
- Smooth example f = sin(2 pi t), M = 2 pi. L = 10, 50, 250 chosen so that grid points do not fall on the extrema (L multiple of 4 gives exactly 4).
- Extra beyond the lecture: E|dW| = sqrt(2/pi), so E sum|dW| = sqrt(2LT/pi) (explains the straight line on the log plot); Jensen remark on E[dW^4] >= dt^2.
- Fig d uses L multiples of 4 for the sine, where the variation sum is exactly 4.
- Lecture slip: variance is exactly 2*T*dt = [L(L-1)+3L] dt^2 - (L dt)^2 + ... stated correctly; lecture's O(dt) not mentioned.

## Numbers and the code that checked them (code/ folder; listing1..4 are the quoted listings, figs.py the figures)
- listing1: sine sums 3.8042 / 3.9921 / 3.9997 (L=10,50,250), squares 1.9098 / 0.3943 / 0.079, bound 2*pi = 6.2832. Ratios of squares 4.84 and 4.99 ("about five times smaller").
- listing2: seed 4, E[Z^4] ~ 2.98, E[dW^4] ~ 0.000298 vs 3 dt^2 = 0.0003 (dt = 0.01).
- listing3: seed 5, 20000 paths: L=100 mean 0.999 var 0.01985 (2Tdt 0.02), P(|S-T|>=0.1) = 0.4771, Chebyshev 2.0; L=1000 mean 1.0 var 0.002, 0.025, 0.2.
- listing4: seed 11, L=4..16384 table as in text (sum sq 0.961 ... 1.001; max 0.75 ... 0.03; sum abs 1.78 ... 102.21; S/max 1.28 ... 33.43; expected 1.6 ... 102.13). Max roughly halves per factor 4 in L (ratios .76,.56,.64,.60,.50,.48).
- figs.py, Fig c (seed 3, 100 paths each): ranges L=10: 0.194 to 2.737; L=100: 0.656 to 1.454; L=1000: 0.845 to 1.103 (text: "0.2 and 2.7", "0.7 and 1.5").
- Arithmetic by hand: 2*T*dt for L=4 is 0.5; E|Y| = 2/sqrt(2 pi) = sqrt(2/pi).
- Every listing in section.tex was extracted and run: output identical to the printed output (check done by script).

## Checks
- inline_check.py: FLAGGED 0.
- pdflatex twice in /tmp/pv6: no `!` errors, no undefined refs (preview defines futurelabels for sec:2.1, 2.1.2, 2.2, 2.3, 2.5, 2.7).
- No dashes (grep), no mention of code folders.
- Figures looked at as PNG: a (sine, 10 steps), b (path, grid 16), c (strip plot), d (log plot). Fine.

## voicecheck (final)
3204 words, 147 sentences, 24 paragraphs

ok   and per 1k words                                      26.22   Feynman 19    Claude 26-34
ok   ", and the" per 1k                                     0.31   Feynman 0.4   Claude 2-6
ok   ", so the/a" per 1k                                    0.94   Feynman 1.1   Claude 8-10
FIX  "if" per 1k                                            3.12   Feynman 6.7   Claude ~1
FIX  in fact / the fact that per 1k                         0.31   Feynman 1.4   Claude 0
FIX  of course / really / quite / perhaps per 1k            0.62   Feynman 3.5   Claude ~0.1
FIX  simple/complicated/difficult/interesting per 1k        0.31   Feynman 3.7   Claude ~0
FIX  will / shall per 1k                                    3.12   Feynman 6     Claude ~0.6
FIX  "our" per 1k                                           0.00   Feynman 2.6   Claude 0.2
ok   contractions per 1k                                    1.25   Feynman 1.0   Claude 0
FIX  average word length (letters)                          4.09   Feynman 4.5   Claude 4.0-4.3
FIX  passive % of sentences                                 8.84   Feynman 21    Claude 6-16
FIX  "The" opens % of sentences                            18.37   Feynman 10    Claude 14-24
FIX  sentence picks up last one (tail-to-head %)           19.18   Feynman 35    Claude 9-25
ok   sentence length spread (SD, words)                    15.66   Feynman 12.3  Claude 7-10
ok   sentences over 40 words %                             10.20   Feynman 9     Claude 0.3-3
ok   sentences of 8 words or fewer %                       14.29   Feynman 11    Claude 15-26
ok   semicolon antithesis "not X; it is Y" %                0.00   Feynman 0.2   Claude 3.5
ok   label closers ("That is X.") per 1k                    0.00   Feynman 0.05  Claude 1.4
ok   personified rules (says/asks for/knows/has no idea) per 1k   0.00   Feynman 0.2   Claude 1-3
FIX  dashes per 1k                                          0.00   Feynman 4.4   Claude 0 unless told
ok   questions % of sentences                               8.16   Feynman 9     Claude 2-5

11 of 22 measures are off. Short texts (<500 words) are noisy: treat rates as hints.

Reading of it: ", and the" down to 0.31 per 1k, no label closers, no "not X; it is Y". Low "if", "of course", "our" counts left as they are (never padded). Short words and low passive are the technical register of the section.

## Doubts for Yize
- Mean value theorem and uniform continuity are used as calculus facts (the lecture does too); Chapter 1 never named them.
- Section refs used: 2.1, 2.1.2, 2.2, 2.3, 2.5, 2.7; the fresh 2.1 has sec:2.1.2 (the three conditions).
