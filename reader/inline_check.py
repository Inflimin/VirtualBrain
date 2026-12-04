#!/usr/bin/env python3
"""Flag inline maths that is more than a plain name. Usage: inline_check.py file.tex [...]
Allowed inline: a single symbol (with subscript), a named object like W(t) or W(t_i), \\Delta t, a plain number, a list of such names separated by commas.
Everything with an operation (= < > + - / ^ root fraction product ~ approx inequality, a bar, a comma-argument like N(0,1)) must be a display."""
import re,sys
BAD=re.compile(r'[=<>+/^|]|\\(sqrt|frac|sim|le|ge|leq|geq|ne|neq|times|cdot|to|approx|in|infty|sum|int|max|min|ln|exp|log|mathbb|mathcal|operatorname|E|P|Var|binom)\b|(?<=[\w}\)])-|-(?=[\\(])')
LESSON='--lesson' in sys.argv
def drop_first_args(s):
    # lesson mode: the first argument of \option, \step, \pair, \chip, \blank, \accept, \mistake may hold a short formula
    out='';i=0
    pat=re.compile(r'\\(option\*?|step|pair|chip|blank|accept|mistake)(\[[^\]]*\])?\s*\{')
    while True:
        m=pat.search(s,i)
        if not m: out+=s[i:]; break
        out+=s[i:m.start()]; j=m.end(); d=1
        while j<len(s) and d: d+= (s[j]=='{')-(s[j]=='}'); j+=1
        out+=m.group(0)[:-1]+'{}'; i=j
    return out
total=0
for f in [a for a in sys.argv[1:] if a!='--lesson']:
    s=open(f).read()
    s=re.sub(r'\\begin\{(verbatim|lstlisting)\}.*?\\end\{\1\}','',s,flags=re.S)
    s=re.sub(r'\\\[.*?\\\]','\n',s,flags=re.S)
    s=re.sub(r'\\begin\{(equation|align|gather|eqnarray)\*?\}.*?\\end\{\1\*?\}','\n',s,flags=re.S)
    s=re.sub(r'(?m)(^|[^\\])%.*$',r'\1',s)
    if LESSON: s=drop_first_args(s)
    for n,line in enumerate(s.split('\n'),1):
        for m in list(re.finditer(r'(?<!\\)\$([^$]+)\$',line))+list(re.finditer(r'\\\((.+?)\\\)',line)):
            t=m.group(1).strip()
            t=re.sub(r'_\{[^}]*\}','_s',t)
            if re.fullmatch(r'-?[\d.]+|\\[A-Za-z]+',t): continue
            if BAD.search(t) or t.count(',')>0 and '(' in t:
                total+=1; print(f'{f}: {t}   <<  {line.strip()[:90]}')
print('FLAGGED',total)
