# TW3750TU Numerical Methods for Stochastic Differential Equations: course structure

This file is the specification that sections are written from. It lists, for each section, what the reader must be
able to do afterwards, what the section must cover, what it must leave for later, what it links back to and forward
to, and which verified assets exist. It contains no prose to be copied. A section is written from its entry here and
from the lecture notes (`knowledge/L1.pdf`), and from nothing else.

Format and voice: `plain-textbook-voice` skill (we, plain even tone, short paragraphs, bold new terms, literal
titles, Introduction that links back and states a problem, closing recap + "What's Next?"). Notation: `\E[X]`,
`\P(\cdot)`, `\Var[X]`, Omega for the outcome set, p_i for probabilities, p(x) for a density, N(mu, sigma^2) for the
normal. Every formula on its own line. Every number checked by code. No exercises or projects in the reader.

## Course in one view

| Chapter | Title | Question it answers |
|---|---|---|
| 1 | Why SDEs, and a Recap of Probability | Why do we need these equations, what does it mean to write them as integrals, and which probability do we need? |
| 2 | Brownian Motion | What is the noise term, as a mathematical object, and how do we simulate it? |
| 3 | Stochastic Integrals (sections 3.2, 3.4 are referred to from Chapter 1) | How is the integral of a noisy function defined? |
| 4 | Numerical methods for SDEs (section 4.6 is referred to from Chapter 1) | How do we compute solutions, and how accurate are they? |

Chapter 1 sections: 1.0 Course Overview, 1.1 Why Stochastic Differential Equations, 1.2 How We Study SDEs,
1.3 From the Differential Equation to the Integral, 1.4 Discrete Random Variables, 1.5 Continuous Random Variables,
1.6 Expectation and Variance, 1.7 Four Inequalities, 1.8 Independence and i.i.d. Variables, 1.9 Normal Random
Variables, 1.10 The Central Limit Theorem, 1.11 The Strong Law of Large Numbers.
Chapter 2 sections: 2.1 Defining Brownian Motion, 2.2 Discretizing a Path, 2.3 Filling In a Path, 2.4 The Scaling
Property, 2.5 Brownian Motion Has No Derivative, 2.6 Variation, 2.7 What This Has to Do with SDEs.
Chapters 3 and 4: outlines to be added when those chapters are written.

Chapter 1 running example (from 1.4 on): toss a coin N times, gain 1 euro per head; fair coin p = 1/2, N = 10.
Chapter 1 running equation (1.1 to 1.3): dx/dt = -x, x(0) = 1, with a fluctuating source of strength sigma = 0.3.

---

## 1.0 Course Overview

Purpose: tell the reader what the course is, how it is assessed, and how Chapter 1 is built, so that 1.1 can start
with the problem and not with logistics.

Learning objectives. After this section the reader can:
- state what the course covers (numerical methods for SDEs) and how it is assessed;
- say what the three parts of Chapter 1 do: motivation (1.1 to 1.3), recap of probability (1.4 to 1.11), and the
  link to Chapter 2.

Must cover:
- assessment: project 45 percent (different topics, groups of two), exam 45 percent (tests theoretical concepts),
  homework 10 percent; schedule is posted later;
- Python examples are given in the recap and posted on Brightspace;
- the prerequisite assumed: a first course on ordinary differential equations and basic calculus;
- the map of Chapter 1 in three or four sentences.

Must not cover: any mathematics of SDEs.
Links back: none (first section). Links forward: 1.1.
Assets: none.

## 1.1 Why Stochastic Differential Equations

Purpose: show, with one equation, that adding an unpredictable source destroys the idea of one solution curve, and
say where and why such equations are used.

Learning objectives. After this section the reader can:
- explain why an ODE with a starting value gives one curve and an equation with a fluctuating source gives a
  different curve on every run;
- say that the solution of such an equation is a family of curves with probabilities, and name the questions we ask
  instead (average, spread, chance of an event);
- name three application areas (weather forecasting, chemical reactions, trajectories of vessels in aerospace) and
  say why uncertainty is present in each;
- distinguish uncertainty in a parameter (a random number, smooth curves) from uncertainty in the equation (a source
  that fluctuates in time, rough curves), and say which one makes an SDE;
- explain what an effective description is, and why a random source does not claim that nature rolls dice.

Must cover:
- ODE dx/dt = -x, x(0) = 1, 0 <= t <= 5, solution e^{-t}, checked by substitution;
- the same equation plus sigma s(t), sigma = 0.3: five runs, all different, compared with e^{-t};
- the term "source term that fluctuates in time"; that the nature of s(t) is deferred to 1.2 and Chapter 2;
- expectation as the average over many runs, written E[x(3)]; question of spread and probability of x < 0;
- definition of stochastic differential equation (an equation in which some term fluctuates in time);
- the three applications, one short paragraph each;
- parameter uncertainty: dx/dt = -a x, a between 0.8 and 1.2, solution e^{-at}; this alone is an ODE with a random
  number, not an SDE;
- fluctuating rate: dx/dt = -(1 + r(t)) x; the noise is multiplied by x, so runs stay positive while the additive
  source lets x go negative (a problem for an amount of chemical);
- definition of effective description; the historical example of a particle in water (Einstein 1905,
  Smoluchowski, Langevin 1908); when the description works (many, rapid, nearly unrelated pushes compared with the
  time scale of x).

Must not cover: what s(t) is (1.2, 2.7); how the computer draws the pushes (Chapter 2); formal definitions of
variance and distribution (1.4 to 1.6; here the spread is described informally).
Links back: a first course on ODEs. Links forward: 1.2 (how to study), 1.4 to 1.11 (language of probability), 2.7.
Verified numbers (code in `reader/ch1/sec1_1/code`): e^{-1} = 0.368; e^{-5} = 0.0067; five runs at t = 5 lie in
[-0.20, 0.18]; first zero crossing at about t = 1.7; time step 0.001; e^{-0.8} = 0.449, e^{-1} = 0.368,
e^{-1.2} = 0.301; spread at t = 3 about 0.19 (additive source) against about 0.012 (fluctuating rate, same random
numbers); fluctuating-rate runs at t = 5 lie in [0.0032, 0.0068]; minimum over all runs 0.0032.
Figures (black ink, existing): s11_a (the ODE solution), s11_b (five noisy runs with the ODE solution dashed),
s11_c (three rates a), s11_d (five runs with fluctuating rate, same pushes as s11_b).

## 1.2 How We Study SDEs

Purpose: say which SDEs can be solved with a formula and which cannot, introduce Euler's method for the rest, and
state the general form of an SDE.

Learning objectives. After this section the reader can:
- solve dx/dt = -x by dividing by x and by the chain rule;
- solve the linear equation dx/dt = -x + sigma s(t) for any given source, with the integrating factor e^{t}, and
  write the solution formula;
- state and use superposition for linear equations, and say why it fails when x is squared;
- say that dx/dt = t - x^2 has no formula (Liouville), and compute its solution with Euler's method;
- write Euler's method for dx/dt = f(x,t) and say that its error is roughly proportional to the step;
- write the general form dx/dt = f(x,t) + g(x,t) xi(t), identify f and g in an example, and say when an SDE is
  linear;
- say why the solution formula for the noisy equation is not yet a solution (we do not know what the integral of
  xi is).

Must cover:
- the course position: only linear SDEs can usually be solved analytically; most need numerical methods; the course
  does both, and analytic solutions serve as tests for numerical ones;
- solution of the plain equation and its check; values x(1), x(2), x(3);
- linear first-order equation: definition, integrating-factor derivation, boxed solution formula, verification by
  differentiating (including the rule for differentiating an integral with a variable upper limit), meaning of the
  factor e^{-(t-u)};
- superposition: statement, proof by adding the equations, failure with the cross term 2 x_1 x_2;
- the equation dx/dt = t - x^2, x(0) = 0: why separation and integrating factor fail; Riccati and Bernoulli form
  a x^2 + b t^n; Liouville's list n = -2 and n = -4k/(2k +- 1); our n = 1 is not on it; Airy functions
  (x = v'/v gives v'' = t v) as a name, not a formula;
- Euler's method: derivation as slope times step, definition for general f, figure comparing steps of 0.25 with an
  accurate curve, table of error against step, code and output;
- an example that does have a formula (dx/dt = -x^3, x = 1/sqrt(1+2t)) so the reader does not think all nonlinear
  equations are hopeless;
- general SDE form; deterministic functions f and g; noise term xi; the two examples (additive: g = sigma;
  fluctuating rate: g = -sigma x); definition of linear SDE with a(t), b(t), c(t), d(t);
- the noisy equation as the linear equation with s = xi; the formula x(t) = e^{-t} + sigma integral of
  e^{-(t-u)} xi(u) du, and why it does not settle the matter yet;
- the hint: only integrals of the noise appear, so state the equation in integral form (1.3).

Must not cover: what xi is (2.7); the definition of the stochastic integral (3.4); error analysis of Euler beyond
the observation that error is roughly proportional to the step (Chapter 4).
Links back: 1.1 (the equation, the five runs, sigma = 0.3). Links forward: 1.3, 2.7, 3.4 (via 1.3), Chapter 4.
Verified numbers (code in `reader/ch1/sec1_2/code`): x(1) = 0.3679, x(2) = 0.1353, x(3) = 0.0498; accurate x(2)
for dx/dt = t - x^2 is 1.1936 (Euler with step 0.0001); Euler at h = 0.25, 0.1, 0.01, 0.001 gives 1.1978, 1.1946,
1.1937, 1.1936 with errors +0.0042, +0.0010, +0.0001, +0.0000 and 8, 20, 200, 2000 steps.
Code to show (real output only): the Euler function and loop printing the table above.
Figures (existing): s12_a (ODE solution thick, five noisy runs thin), s12_b (nonlinear equation, accurate curve and
Euler circles at h = 0.25).

## 1.3 From the Differential Equation to the Integral

Purpose: replace the derivative by an integral, so that an equation can make sense when its solution has no slope,
and say what then has to be defined.

Learning objectives. After this section the reader can:
- derive the integral equation x(t) = x(t_0) + integral of f(x(s), s) ds from dx/dt = f(x,t), x(t_0) = x_0;
- show that the integral equation implies the differential equation and the initial value (equivalence, with
  continuity of f along the path as the condition);
- check the integral equation on dx/dt = -x, x(0) = 1, and read the integral as an area and the path as the
  running total of that area;
- say why the integral form can make sense for a path with no tangent;
- say what must be defined next (the integral of a highly irregular f) and why that requires random variables.

Must cover:
- derivation by integrating both sides, with s as the integration variable;
- the converse: put t = t_0, then differentiate with the fundamental theorem;
- the remark that the integral equation is not a solution formula (x is on both sides);
- the example dx/dt = -x: f along the path is -e^{-s}; integral from 0 to 1 is -0.6321; x(1) = 0.3679; figure of
  the area and figure of the path falling by the same amount;
- a numerical check by computer: 1000 midpoint strips of width 0.001 give area -0.6321; Euler with step 0.0001
  (10000 steps) gives 0.3679; code and output;
- the task, as in the lecture: give a definition of the integral of f(x(s), s) ds when f is highly irregular;
  noted that smooth f needs nothing new; the definition comes in Lecture 2 / section 3.4;
- why random variables follow: the integral of noise is random, so we need distributions, averages, variances;
  that 1.4 to 1.11 recap them with Python examples, starting from the coin game.

Must not cover: the definition of the stochastic integral (3.4); Brownian motion (Chapter 2).
Links back: 1.2 (general SDE form, Euler's method, the hint at the end). Links forward: 1.4 (coin game), 3.4.
Verified numbers (code in `reader/ch1/sec1_3/code`): area -0.6321; 1 + area = 0.3679; Euler 0.3679; drop
1 - 0.368 = 0.632.
Figures (existing): s13_a (f along the path with hatched area up to t = 1), s13_b (path x(s), drop 0.632).
