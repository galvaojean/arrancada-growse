P='/home/claude/g/index.html';s=open('/home/claude/m/base9.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:140]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
exec(open('/home/claude/m/d1.py').read())
import os
for f in('d2.py','d3.py','d4.py','d5.py','d6.py','d7.py','d8.py','d9.py','d10.py'):
    if os.path.exists('/home/claude/m/'+f): exec(open('/home/claude/m/'+f).read())
open(P,'w').write(s)
