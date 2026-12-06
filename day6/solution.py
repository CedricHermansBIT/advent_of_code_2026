from collections import defaultdict
from math import sqrt
connections=defaultdict(set)

#get connections
with open("input.txt") as ifile:
    for line in ifile:
        spline=line.strip().split("-")
        for i in spline[1].split(","):
            connections[spline[0]].add(i)
            connections[i].add(spline[0])
#print(connections)

# get any corner
for c,i in connections.items():
    if len(i)==2:
        break

map=[[c]]

def remove_deps(c):
    for k in connections[c]:
        if c in connections[k]:
            connections[k].remove(c)

def find_conn(c,n):
    for k in connections[c]:
        if len(connections[k])==n and k not in used:
            return k

def find_double_conn(c,j):
    for k in connections[c]:
        if k in connections[j] and k not in used:
            return k
    assert False

print(connections)
total_elem=len(connections.keys())
side_len = int(sqrt(total_elem))
used=set()

c=map[-1][-1]
print(total_elem)
row=0
while sum(len(row) for row in map) < total_elem:
    remove_deps(c)
    if len(map[-1])==side_len:
        c=map[-1][0]
        map.append([])
        row+=1
    if row==0:
        k=find_conn(c,1 if len(map[-1])==side_len-1 else 2)
        if k:
            map[-1].append(k)
        else:
            map[-1].append(k:=find_conn(c,1))
    else:
        print(map, len(map))
        k=find_double_conn(c,map[-2][len(map[-1])])
        map[-1].append(k)
    c=k
    used.add(k)

print("p1:",map[20][20])

coords=[[0,0],[0,0],[0,0],[0,0]]

for i,r in enumerate(map):
    for j,c in enumerate(r):
        match c:
            case "1":
                coords[0]=[i,j]
            case "2":
                coords[1]=[i,j]
            case "3":
                coords[2]=[i,j]
            case "2026":
                coords[3]=[i,j]

need=[[47,30],[29,59]]

if coords[0][0]<coords[1][0]:
    for i in range(len(coords)):
        coords[i][0]=abs(coords[i][0]-41)
if coords[0][1]>coords[1][1]:
    for i in range(len(coords)):
        coords[i][1]=abs(coords[i][1]-41)

dify=coords[0][0]-need[0][0]

for i in range(len(coords)):
    coords[i][0]-=dify

difx=coords[0][1]-need[0][1]

for i in range(len(coords)):
    coords[i][1]-=difx
print(coords)

print(f"p2: {coords[3][0]},{coords[3][1]}")
exit()

# First solve was manual
while True:
    print(coords)
    x=input()
    if x.startswith("x"):
        for i in range(len(coords)):
            coords[i][1]+=int(x[1:])
    if x.startswith("y"):
        for i in range(len(coords)):
            coords[i][0]+=int(x[1:])
    elif x.startswith("fx"):
        for i in range(len(coords)):
            coords[i][1]=abs(coords[i][1]-41)
    elif x.startswith("fy"):
        for i in range(len(coords)):
            coords[i][0]=abs(coords[i][0]-41)
            
