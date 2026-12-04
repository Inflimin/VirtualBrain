# Section 2.5 Brownian Motion Has No Derivative (fresh, skill 104 voice)

## Plain explanation
A path with a slope would flatten under a magnifying glass. Brownian motion does not, because scaling says a magnified piece is Brownian again. In numbers: the chord slope W(h)/h at 0 is Y/sqrt(h), so for h = 1/n^4 it is n^2 Y, which beats n unless |Y| < 1/n, a band whose probability goes to 0. So no finite bound on the chord slopes, so no derivative.

## Gaps and honest caveats
- One path proves nothing: hence the probability argument (2.5.4, 2.5.5).
- "Differentiable => chord slopes bounded" is stated and used (2.5.1, 2.5.5). Countable union over whole numbers B: one sentence ("adding zero over every whole number still gives zero"), not proved.
- Fixed t only. Nowhere differentiable simultaneously is stated as true (Paley, Wiener, Zygmund 1933), not proved. Weierstrass 1872 mentioned.
- Lecture slip: p7 says V(t)=W(c^2 t)/c is Brownian on [0,c^2 T]; correct interval is [0,T/c^2]. Stated correctly, nothing said about the notes. With c=n^2 and T=1 the interval is [0,1/n^4], exactly the time used.
- Scope: L2 pp 8-10 contain the end of the scaling check (belongs to 2.4, restated briefly in 2.5.2) and the non-differentiability argument; the "Variation of a function" mean value theorem starts on p10 and belongs to 2.6 (pp 10-13), so it is not here (bridge only).

## Beat table (subsections)
2.5.1 slope = limit of chord slope; bounded if it exists; sine and corner contrast; at 0 it is W(h)/h.
2.5.2 magnifying glass (Fig a whole path, Fig b first 1/256): ragged again; scaling property restated with its three checks.
2.5.3 one path, h = 1/n^4, n=2..32 (listing 1, table, Fig c): chord slopes grow, sine stays at 1; doubt "one wild path?".
2.5.4 scaling with c=n^2 turns time 1/n^4 into time 1: P(|W(h)|/h>n)=P(|W(1)|>1/n); faster route via condition 2; why fourth power (h=1/n^2 gives fixed P(|Y|>1)=0.3173).
2.5.5 probability to 1 (Fig d bell with bands; bound 1-0.7979/n; listing 2, table); consequence: bounded slopes have probability zero.
2.5.6 other times (increment has law of W(h)); what is not shown; bridge to 2.6, 2.7.

## Judgment calls
- Running example: seed 25, T=1, L=2^20 steps, dt=2^-20 (so that h=1/n^4 for n=2,4,8,16,32 is a grid point). Path built by cumsum in figs.py, by a plain loop in listing 1; identical values (checked: W(2^-8)=0.10522 in both).
- Probabilities by strips (1000 midpoint strips, taught in 1.3/1.5), no erf, no scipy.
- Figures: a whole path, b first 1/256 of the time, c chord slopes k=1..20 with sine dashed, d bell with bands n=2 dashed, n=10 dotted. All black.
- No boxes except mainconcept; no dashes; inline_check FLAGGED 0.

## Numbers and code (code/l1.py, l2.py, check.py, figs.py)
l1.py output (seed 25): n=2 h=0.0625 W=0.27009 slope 4.32; n=4 0.0039062 0.10522 26.94; n=8 0.0002441 0.01064 43.57; n=16 0.0000153 0.00482 315.69; n=32 0.0000010 0.00035 362.54; sin(h)/h 0.999349, 0.999997, 1.0, 1.0, 1.0. All slopes exceed n (check.py True).
l2.py: half width 1: 0.3173; n=2: 0.6171 (bound 0.6010); 10: 0.9203 (0.9202); 100: 0.9920; 1000: 0.9992. 2/sqrt(2 pi)=0.79788 -> 0.7979.
figs.py prints chord slopes k=1..20; text says "hundreds" (largest sizes about 630 at k=18 and 363 at k=20), figure shows them. Axis range of Fig b up to 0.12, Fig a up to 2 (read from the PNGs).

## voicecheck (final)
No CLAUDE WORD flags. Counts: and 24.4/1k, ", and the" 2.5, "if" 3.8, passive 5.5%, questions 4.6%, tail-to-head 21%, no dashes by rule, no contractions. Left as diagnosis; nothing inserted to raise counts.

## Open questions
- Is the countable-union sentence acceptable for a course that has not taught measure? (kept to one plain sentence)
- Figure/table numbers in the preview are local.
