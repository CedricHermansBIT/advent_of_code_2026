with open("input.txt") as ifile:
    txt=ifile.read()

counts={x: txt.split().count(x) for x in set(txt.split())}

top3=sorted(counts.items(), key=lambda x: x[1],reverse=True)[:3]
top3=map(int,[t[0] for t in top3])
x=1
for y in top3:
    x*=y
print(x)

bot3=sorted(counts.items(), key=lambda x: x[1])[:3]
bot3=map(int,[t[0] for t in bot3])
x=1
for y in bot3:
    x*=y
print(x)
