test="[9] [*9] [/2] [1->9] [oct] [bksp]".split()
input="[oct] [1->9] [9] [/3] [0->5] [*9] [bksp] [*7] [4]".split()
preprocessed=set()
for t in input:
    if "->" in t:
        preprocessed.add(("ch",(t[1],t[4])))
    elif t[1].isnumeric():
        preprocessed.add(("nu",int(t[1])))
    elif t[1].isalpha():
        preprocessed.add((t[1:-1],))
    else:
        preprocessed.add((t[1],int(t[2])))

solutions=set()
print(preprocessed)

def new_number(n,p):
    match p[0]:
        case "nu":
            cn=n*10+p[1]
        case "*":
            cn=n*p[1]
        case "/":
            cn=n//p[1]
        case "bksp":
            cn=n//10
        case "ch":
            cn=int(str(n).replace(p[1][0],p[1][1]))
        case "oct":
            cn=int(oct(n)[2:])
    return cn if cn<10000 else n

def button(current,t=3,preprocessed=preprocessed):
    if t==0:
        global solutions
        solutions.add(current)
        return current
    for p in preprocessed:
        button(new_number(current,p),t-1)

button(0)

print("p1:",sum(solutions))

solutions=set()
tested=set()

def button2(current):
    for p in preprocessed:
        global tested
        if (current,p) in tested:
            #print("Early return")
            return
        global solutions
        tested.add((current,p))
        cn=new_number(current,p)
        solutions.add(cn)
        #print(cn)
        button2(cn)

import sys
sys.setrecursionlimit(10**6)

button2(0)
print("p2:",sum(solutions))
