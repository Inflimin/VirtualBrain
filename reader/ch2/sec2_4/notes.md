# Section 2.4 The Scaling Property (fresh, skill 104 voice)

## Plain explanation (Feynman Technique, step 1)
If you magnify a small piece of a smooth curve it becomes a straight line. If you take a small piece of the grain's path and
blow it up, stretching time by a factor and heights by the SQUARE ROOT of that factor, you get a path that is again Brownian.
Reason: variance grows like time, so 4 times the time gives 2 times the spread. Equal magnification (4 and 4) gives a wilder path.

## Gaps and honest caveats (steps 2 to 4)
- A picture of one blown up piece proves nothing; the claim is about distributions. Doubt quoted: "you made it out of the first path".
- V is NOT the same path as W, only the same distribution. Said in 2.4.6.
- Only the pairing (time c^2, height c) works. Figure b shows the wrong pairing.
- Independence of V's increments needs a step the lecture skips: "dividing by c keeps independence". Done with the 1.8.2 definition (product rule for all functions g, h; use g(x/c)).
- Continuity of V's paths: one sentence (composition with a continuous time change).
- Slip in the lecture (stated correctly, no comment in the text): the lecture says V is BM over [0, c^2 T]; it is over [0, T/c^2] (need c^2 t <= T). Checked: c = 1/2 gives [0, 4T], which is what our picture needs.
- Lecture p8 continues with non differentiability (W(h)/h, h = 1/n^4, c = n^2): that belongs to Section 2.5; only a bridge here.
- "fractal-like": credited Mandelbrot for the word fractal, statistical sense only.

## Beat table
| Para / subsection | reader knows | point | why next |
|---|---|---|---|
| intro | sqrt(4)=2 from 2.1.3 | fixed rule between scales; doubt "small piece straightens" | look at it |
| 2.4.1 | step recipe 2.2 | figure a path with quarter; fig b equal magnification wilder; fig c height x2 fits; objection "you built it from the first" | state formula, test conditions |
| 2.4.2 | pictures | V(t)=W(c^2 t)/c, domain [0,T/c^2], conditions restated | check them |
| 2.4.3 | conditions | C1 and C2 (both forms, stationarity), c=1/2 numbers, wrong pairing 4 -> twice as much | C3 |
| 2.4.4 | C1,C2 hold | C3 via 1.8.2 product rule with g(x/c); continuity; conclusion | meaning on the grid |
| 2.4.5 | scaling property | grid: step 1/64 * 2 = 1/32 = sqrt(1/1024); general cancellation; check by listing | what it means |
| 2.4.6 | all above | same distribution per t, W(4t) ~ 2W(t); self similarity; what is the same; question about straightening, bridge to 2.5 | end |

## Judgment calls
- Figures: a = path with first quarter thick (seed 14, L = 4096), b = quarter with time x4 and height x4 (equal magnification, same vertical scale), c = time x4, height x2. Figure b before c on purpose: show the obvious try first, let it fail.
- Seed 14 chosen from a scan of seeds 1..39 (code/seeds.py) because the first quarter has both signs.
- Statements read off the figure ("climbs past the mark 2", whole path never near it): computed in code/figs.py: max |4W(t/4)| = 2.189, whole path range -0.749 to 0.946. No listing in the text (axis readings).
- Code: only one listing (the three quoted numbers 1.00, 0.50, 3.99). No code for the path (seed 14 stated, not quoted numbers).
- Hyphens avoided in compounds as far as possible ("self similarity" written "similar to itself"); no dashes.

## Numbers and the code that checked them
- 1/64 = 0.015625, 1/32 = 0.03125 = sqrt(1/1024) = 2 sqrt(1/4096); 4096/4 = 1024 (python one liner, see below).
- 1.00, 0.50, 3.99: code/check1.py (identical to the listing, seed 24, n = 200000). Theory: 1, 1/2, 16 * 1/4 = 4.
- Figure numbers: W(1/4) = -0.334, V(1) = -0.668, max|4W| = 2.189 (code/figs.py); not quoted in the text.

## voicecheck
See voice.txt (copied below). No CLAUDE WORD flags; no ", and the" chain; no "not X; it is Y". Low shall/will and 'of course' count left as is (never padded).
inline_check.py: FLAGGED 0. grep for dashes: none.

## Open questions
- The text calls the continuity of V one sentence; Wiener's continuity is taken from 2.1.
- 2.4.6 mentions Mandelbrot for "fractals" (not in the lecture); remove if not wanted.
```
2436 words, 111 sentences, 19 paragraphs

FIX  and per 1k words                                      29.56   Feynman 19    Claude 26-34
ok   ", and the" per 1k                                     0.00   Feynman 0.4   Claude 2-6
ok   ", so the/a" per 1k                                    0.41   Feynman 1.1   Claude 8-10
ok   "if" per 1k                                            4.11   Feynman 6.7   Claude ~1
FIX  in fact / the fact that per 1k                         0.00   Feynman 1.4   Claude 0
FIX  of course / really / quite / perhaps per 1k            0.41   Feynman 3.5   Claude ~0.1
FIX  simple/complicated/difficult/interesting per 1k        0.00   Feynman 3.7   Claude ~0
FIX  will / shall per 1k                                    1.64   Feynman 6     Claude ~0.6
ok   "our" per 1k                                           2.46   Feynman 2.6   Claude 0.2
FIX  contractions per 1k                                    0.41   Feynman 1.0   Claude 0
FIX  average word length (letters)                          4.14   Feynman 4.5   Claude 4.0-4.3
FIX  passive % of sentences                                12.61   Feynman 21    Claude 6-16
ok   "The" opens % of sentences                            13.51   Feynman 10    Claude 14-24
FIX  sentence picks up last one (tail-to-head %)           17.27   Feynman 35    Claude 9-25
ok   sentence length spread (SD, words)                    17.42   Feynman 12.3  Claude 7-10
ok   sentences over 40 words %                             18.02   Feynman 9     Claude 0.3-3
FIX  sentences of 8 words or fewer %                       21.62   Feynman 11    Claude 15-26
ok   semicolon antithesis "not X; it is Y" %                0.00   Feynman 0.2   Claude 3.5
ok   label closers ("That is X.") per 1k                    0.00   Feynman 0.05  Claude 1.4
ok   personified rules (says/asks for/knows/has no idea) per 1k   0.00   Feynman 0.2   Claude 1-3
FIX  dashes per 1k                                          0.00   Feynman 4.4   Claude 0 unless told
ok   questions % of sentences                               9.91   Feynman 9     Claude 2-5

11 of 22 measures are off. Short texts (<500 words) are noisy: treat rates as hints.
```
