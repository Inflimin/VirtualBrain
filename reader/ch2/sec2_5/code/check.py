# confirms the numbers quoted in the text, using l1 and l2 outputs
import subprocess
o1=subprocess.run(["python3","l1.py"],capture_output=True,text=True).stdout
print(o1)
rows=[l.split() for l in o1.strip().split("\n")[1:]]
print("all chord slopes exceed n:",all(float(r[3])>int(r[0]) for r in rows))
print(subprocess.run(["python3","l2.py"],capture_output=True,text=True).stdout)
