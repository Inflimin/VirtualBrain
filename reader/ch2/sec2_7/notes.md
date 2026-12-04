# Section 2.7 "What This Has to Do with SDEs" (K = 7), fresh, skill104 voice

## Plain explanation (Feynman Technique step 1)
Chapter 1 left two promises: how big is the computer's push, and what is the noise xi(t) in dx/dt = -x + sigma xi(t) (1.1 says Chapter 2, 1.2.5 says Section 2.7).
The noise pushes at every moment and pushes at different moments have nothing to do with each other: that is what the increments of W do. So pretend dW/dt = xi.
W has no derivative, so look at the quotient D_h(t) = (W(t+h) - W(t))/h. Its variance 1/h blows up, but its covariance at two times is a tent of area one, which has a limit as an integral operator: the Dirac delta.
So xi would be mean zero with covariance delta(s-t): white noise. On the grid this is Delta W_i = sqrt(dt) Z_i, which is what the computer did in 1.1.

## Gaps and misconceptions handled (steps 2 to 4)
- "W has no derivative, so dW/dt is nonsense" (quoted objection in 2.7.1, answered by the lecture's word "pretend" and the honest programme).
- "A thing zero except at one point and infinite there has no area, but the tents have area one" (2.7.4); answered by never taking the area of the limit, only the limit of the integral against a smooth function (sifting property proved in a few lines with the bound m_h).
- "Why sqrt(dt) and not dt?" (2.7.6): N dt^2 = T dt -> 0, N dt = T.
- Honest caveat: the quotients have no limit; only their covariances do; the integral against dW with g depending on x is Section 3.4 (Ch 1.3.4 promised 3.4). Ito not named.

## Beat table (one row per block)
| block | reader knows | point | why next |
|---|---|---|---|
| intro | noisy equation, two promises | what has the grain to do with the push | motivates the identification |
| 2.7.1 | W increments independent, var Delta t | xi Delta t ~ increment of W, so xi "=" dW/dt (lecture: pretend), white noise name, SDE form | objection: no derivative |
| 2.7.2 | W has no derivative | quotient D_h, mean 0, var 1/h, figs a, b, c | cannot be limit at one time, ask for two times |
| 2.7.3 | min(s,t) from 2.1.4 | d_h(s) by four terms, four cases, tent, area 1, listing 1, fig d | what is left as h -> 0 |
| 2.7.4 | tent of area 1 | delta by sifting (proof with m_h), Dirac, listing 2 | now state xi's properties |
| 2.7.5 | delta | E xi = 0, E xi(t)xi(s) = delta; grid version | back to the equation |
| 2.7.6 | grid version | push size sqrt(dt), Euler with g dW, why not dt, fig e, formula for x(t) as sum, variance via diagonal, listing 3, caveat, bridge to 3.4 | end |

## Lecture items covered (L2 p13 end, p14)
"What does all this have to do with SDEs", x' = f + xi g, white noise, no correlation, pretend dW/dt := xi, heuristics, d_h(s) for fixed t and h, claim d_h -> delta_0(s-t), the four-term expansion, the min formula, piecewise linear with corners at t-h, t, t+h, d_h(t-h) = d_h(t+h) = 0, d_h(t) = 1/h, tent, integral 1, conclusion d_h vanishes like delta. All present. (Infinite variation is end of 2.6, referenced only.)

## Judgment calls
- Running example: ONE path, T = 1, step 0.0001 (L = 10000), np.random.default_rng(27), path built as cumsum of sqrt(dt)*standard_normal (the 2.2 recipe). Fig a. The same increments drive the noisy equation in fig e.
- Noise samples are called Z_i (not xi_i) because xi(t) is the noise in Chapter 1 and here.
- delta written delta_0(s-t) as in the lecture. Dirac named; "needed it in quantum mechanics" (true historically).
- The sifting property is proved (tent area 1, |.| <= m_h) so the delta is "built" as the brief asks; the proof uses only strips, continuity, a bound.
- The payoff for SDEs: sum form of the Chapter 1 formula; variance sigma^2 (1 - e^{-2t})/2 via independence (only the diagonal survives, which is the delta); checked by Euler simulation (listing 3). Explains the spread of Fig 1.1.b (long time sd sigma/sqrt 2 = 0.2121). I did not use double integrals.
- Fig e is the Chapter 1 equation driven by the running path (T = 1 instead of 5).
- Figures: a path; b quotient h = 0.1; c quotient h = 0.001 (same vertical scale +-140); d three tents; e noisy equation run. Black ink, PNG and PDF, dpi 200.
- Labels used: sec:1.1.1, 1.2.4, 1.2.5, 1.3.4, 1.8.5, 1.8.6, 1.9.4, 1.9.5, fig:1.1.b (Chapter 1) and, as future labels, sec:2.1.1, 2.1.2, 2.1.4, 2.2, 2.5, 2.6, 3.4 (defined by \futurelabel in preview.tex only).
- Used from other sections only what the brief's map says: 2.1 conditions and min(s,t) (labels 2.1.1, 2.1.2, 2.1.4 follow the fresh 2.1), 2.2 sqrt(dt) Z, 2.5 no derivative, 2.6 sum of |increments| unbounded.

## Numbers and the code that checked them
All in code/ (l1.py, l2.py, l3.py are the three listings in the text, verbatim; figs.py makes the figures).
- Listing 1 (l1.py, seed 3): variance of quotient 9.94 (1/h = 10), s = 0.50, 0.45, 0.40, 0.30 give 9.94, 4.98, 0.04, -0.03; formula 10, 5, 0, 0.
- Listing 2 (l2.py): phi(t) = 0.8776; h = 0.5, 0.1, 0.01, 0.001: area 1.0000 each, integral 0.8595, 0.8769, 0.8776, 0.8776.
- Listing 3 (l3.py, seed 5): mean of x(1) 0.3679 (e^-1 = 0.3679), variance 0.0385, formula sigma^2(1 - e^-2)/2 = 0.0389, long time sd sigma/sqrt2 = 0.2121.
- 1/sqrt(0.1) = 3.16 -> 3.2; 1/sqrt(0.001) = 31.6 (figs.py also prints the sample std of the quotients on the running path: 3.2 and 31.5, max |D| 8.0 and 125.3, so the +-140 axis holds it).
- Hand algebra (four cases of d_h) was checked symbolically by hand and by the simulation of listing 1; also the triangle area 1 by listing 2.
- Dashes: grep for --- and the em dash finds nothing. inline_check.py: FLAGGED 0.

## voicecheck output (section.tex)
2603 words, 115 sentences, 25 paragraphs

FIX  and per 1k words                                      31.89   Feynman 19    Claude 26-34
FIX  ", and the" per 1k                                     2.31   Feynman 0.4   Claude 2-6
ok   ", so the/a" per 1k                                    0.77   Feynman 1.1   Claude 8-10
FIX  "if" per 1k                                            3.07   Feynman 6.7   Claude ~1
FIX  in fact / the fact that per 1k                         0.00   Feynman 1.4   Claude 0
FIX  of course / really / quite / perhaps per 1k            1.54   Feynman 3.5   Claude ~0.1
FIX  simple/complicated/difficult/interesting per 1k        0.00   Feynman 3.7   Claude ~0
FIX  will / shall per 1k                                    1.92   Feynman 6     Claude ~0.6
FIX  "our" per 1k                                           0.77   Feynman 2.6   Claude 0.2
ok   contractions per 1k                                    1.15   Feynman 1.0   Claude 0
FIX  average word length (letters)                          4.06   Feynman 4.5   Claude 4.0-4.3
FIX  passive % of sentences                                10.43   Feynman 21    Claude 6-16
FIX  "The" opens % of sentences                            15.65   Feynman 10    Claude 14-24
FIX  sentence picks up last one (tail-to-head %)           18.42   Feynman 35    Claude 9-25
ok   sentence length spread (SD, words)                    16.59   Feynman 12.3  Claude 7-10
ok   sentences over 40 words %                             12.17   Feynman 9     Claude 0.3-3
ok   sentences of 8 words or fewer %                        8.70   Feynman 11    Claude 15-26
ok   semicolon antithesis "not X; it is Y" %                0.00   Feynman 0.2   Claude 3.5
ok   label closers ("That is X.") per 1k                    0.00   Feynman 0.05  Claude 1.4
ok   personified rules (says/asks for/knows/has no idea) per 1k   0.00   Feynman 0.2   Claude 1-3
FIX  dashes per 1k                                          0.00   Feynman 4.4   Claude 0 unless told
ok   questions % of sentences                               6.96   Feynman 9     Claude 2-5

13 of 22 measures are off. Short texts (<500 words) are noisy: treat rates as hints.

Reading of the output: no CLAUDE WORD flags. The "and" rate (32 per 1k) is inflated by "and" joining displays and by lists of cases; ", and the" 2.3 per 1k was worked down from 3.9 by rewriting sentences into "which / so that / since" joins. Words that Claude lacks were not inserted to raise counts. Passive rate 10 percent is a little low (little history to narrate in this section).

## Doubts for the owner
- Seed 27 is stated in Figure 1's caption (the brief asks for a fixed seed stated). Other sections may use another seed for "the" running path; if they must show the same path, change the seed in code/figs.py and the caption.
- "Dirac, who needed such a thing in quantum mechanics before the mathematicians had a place for it" is an historical aside; remove if you prefer nothing beyond the lecture.
- Section 2.5 and 2.6 are cited for "no derivative" and "sum of the sizes of the increments unbounded" (lecture p13); check those sections state them in that form.
