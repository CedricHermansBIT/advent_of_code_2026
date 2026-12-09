with open("test.txt") as ifile:
    seed=ifile.readline().split(":")[1].strip()
    start=int(ifile.readline().split(":")[1].strip()) #+100000000000000
    length=int(ifile.readline().split(":")[1].strip())

print(seed,start,length)
print("".__dir__())
def getnext(seed,i=0):
    if i==0:
        return seed+seed[0]
    return seed+seed[2*i:2*i-i-1:-1]

i=0
while len(seed)<(start+length):
    seed=getnext(seed,i)
    i+=1
    print(len(seed))

print(seed[start-1:start+length-1])



#abcde
t="abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
#for c in t:
#    print(ord(c)-97,end="")
#print()
#abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
#01234021432204341204234120022341234022341143402234021434022324021434022
#(5+)1+2+3+4+5


def reduce(s,i=0):
    print(s)
    if s<5:
        print("yay")
        return (s,["a","b","c","d","e"][s])
    else:
        len_new=0
        iter=0
        while s+i>(5+len_new-1):
            len_new+=(iter:=iter+1)
        print((5+len_new-1)-(s+i))
        return reduce((iter-1)+((5+len_new-1)-(s+i)),i)

print(reduce(5))
#exit()

#print(start,length)
for i,s in enumerate(range(start,start+length)):
    x=reduce(s,i)
    print(x)


#i=0
#n=0
#while 11>=(5+i):
#    i+=(n:=n+1)
#print(n)

