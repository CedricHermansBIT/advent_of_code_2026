import itertools
import re

total=0
with open("input.txt") as ifile:
    for line in ifile:
        print(line)
        uniques="".join(set(line.strip().replace("?","")))
        print(uniques)
        if len(uniques)==0:
            print("special case: 1")
            total+=1
            continue
        for i in range(len(uniques),len(line)):
            for x in itertools.product(uniques,repeat=i):
                #print(x)
                for n,letter in enumerate(line.strip()):
                    if (letter!="?" and x[n%len(x)]!=letter):
                        #print(x[n%len(x)], letter)
                        break
                else:
                    print(line.strip(),"match found at",i,"letters!","".join(x))
                    total+=i
                    break
            else:
                continue
            break
print("p1:",total)


with open("input.txt") as ifile:
    line="".join([x.strip() for x in ifile.readlines()])
    print(line)

len_line=len(line.strip())
pattern=[]
count=0
for letter in line:
    count+=1
    print(count)
    if letter=="?":
        pattern+=["."]
    else:
        pattern+=["[?"+letter+"]"]
    testpattern=(pattern*((len_line//count)+1))[:len(line)]
    if re.match("^"+"".join(testpattern),line):
        print(count, "".join(testpattern))
        break
