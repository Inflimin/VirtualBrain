#!/usr/bin/env python3
"""Structural lesson check (stand-in for the app's lessoncheck.mjs): python3 lessoncheck.py <lesson.tex> ..."""
import re, sys, os
Q = ['mcq','solve','mselect','blanks','order','match','freeresponse','codetask']
W = ['iplot','figslider','runcode']
bad = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read(); out = []
    body = s.split(r'\begin{document}')[-1].split(r'\end{document}')[0]
    steps = re.split(r'(?m)^\\section\{', body)[1:]
    types = []; qids = []
    for i, st in enumerate(steps, 1):
        name = st.split('}')[0]
        if not re.match(r'\s*\\say\{', st.split('\n',1)[1].lstrip('\n') if '\n' in st else ''): out.append(f'step {i} "{name}": \\say must come right after \\section')
        m = re.search(r'\\begin\{(%s)\}' % '|'.join(Q), st)
        types.append(m.group(1) if m else ('widget' if re.search(r'\\begin\{(%s)\}' % '|'.join(W), st) else 'text'))
        for q in re.findall(r'\\qid\{([^}]*)\}', st): qids.append(q)
        say = re.search(r'\\say\{(.*?)\n?\}\s*(?=\n|$)', st, re.S)
        if say:
            t = say.group(1)
            if re.search(r'[\\{}$]', t): out.append(f'step {i}: \\say has TeX characters')
            n = len(t.split())
            if not 30 <= n <= 120: out.append(f'step {i}: \\say has {n} words (want 40 to 110)')
        for env in re.findall(r'\\begin\{(\w+)\}', st):
            if st.count('\\begin{%s}' % env) != st.count('\\end{%s}' % env): out.append(f'step {i}: unbalanced {env}')
        for m in re.finditer(r'\\begin\{mcq\}(.*?)\\end\{mcq\}', st, re.S):
            n = len(re.findall(r'\\option\*', m.group(1)))
            if n != 1: out.append(f'step {i}: mcq with {n} \\option*')
        for m in re.finditer(r'\\frame\{([^}]*)\}', st):
            pass
    gq = [t for t in types if t in Q]
    if len(steps) < 8 or len(steps) > 16: out.append(f'steps {len(steps)} (want 8 to 16)')
    if len(gq) < 5: out.append(f'questions {len(gq)} (want 5+)')
    if len(set(gq)) < 4: out.append(f'question types {len(set(gq))} (want 4+)')
    for a, b in zip(types, types[1:]):
        if a == b and a in Q: out.append(f'same question type twice in a row: {a}')
        if a == b == 'text': out.append('two reading-only steps in a row')
    if len(qids) != len(set(qids)): out.append('duplicate \\qid')
    if re.search(r'---|—|(?<![-\w])--(?![-\w])', body): out.append('dash found')
    for p in set(re.findall(r'/img/lessons/(tw-2-\d/[\w.\-]+)', s)):
        cand = [os.path.join(os.path.dirname(os.path.abspath(f)), 'figs', p), os.path.join('/mnt/project-files/lessons/ch2-fresh/figs', p)]
        if not any(os.path.exists(c) for c in cand): out.append('missing picture ' + p)
    print(os.path.basename(f), '| steps', len(steps), '| questions', len(gq), '| types', sorted(set(gq)))
    print('  sequence:', ' '.join(types))
    if out: bad += 1; [print('  !', o) for o in out]
    else: print('  OK')
sys.exit(1 if bad else 0)
