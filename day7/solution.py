coords={}
from collections import defaultdict
unsolved=defaultdict(list)

outfile=open("test.dot","w")
outfile.write("digraph { rankdir=\"LR\"; rank=same;\n")

source_nodes=[]
with open("input.txt") as ifile:
    for line in ifile:
        spline = line.strip().split()
        if "at" in spline:
            coords[spline[0]]=[int(x) for x in spline[-1].split(",")]
            outfile.write(f"{spline[0]}->\"{coords[spline[0]]}\"\n")
            source_nodes.append(spline[0])
        else:
            if "between" in spline:
                unsolved[spline[0]].append([spline[3],spline[5]])
                outfile.write(f"{spline[0]}->{{{spline[3]},{spline[5]}}}\n")
            else:
                unsolved[spline[0]].append([spline[-1]]+spline[2].split(","))
                inv=[-int(x) for x in spline[2].split(",")]
                tj_inv=",".join(map(str,inv))
                unsolved[spline[-1]].append([spline[0]]+[-int(x) for x in spline[2].split(",")])
                outfile.write(f"{spline[0]}->{spline[-1]} [comment=\"{spline[2]}\"]\n")
                outfile.write(f"{spline[-1]}->{spline[0]} [comment=\"{tj_inv}\"]\n")
outfile.write("{ rank=source;"+";".join(source_nodes)+"}")
outfile.write("\n}\n")
outfile.close()
keys=[]
psolved=len(coords.keys())-1
while len(unsolved.keys())>0:
    keys=list(unsolved.keys())
    if psolved==len(coords.keys()):
        break
    psolved=len(coords.keys())
    for k in keys:
        for v in unsolved[k]:
            if "PSSKB" in v:
                print(k,v)
            #between
            if len(v)==2:
                if v[0] in coords and v[1] in coords and k not in coords:
                    #we have both other coords
                    c1=coords[v[0]]
                    c2=coords[v[1]]
                    c3=[(c1[0]+c2[0])/2,(c1[1]+c2[1])/2]
                    coords[k]=c3
                elif k in coords and v[0] in coords and v[1] not in coords:
                    c1=coords[k]
                    c2=coords[v[0]]
                    coords[v[1]]=[c1[0]+(c1[0]-c2[0]),c1[1]+(c1[1]-c2[1])]
                elif k in coords and v[1] in coords and v[0] not in coords:
                    c1=coords[k]
                    c2=coords[v[1]]
                    coords[v[0]]=[c1[0]+(c1[0]-c2[0]),c1[1]+(c1[1]-c2[1])]
            #+ or -
            else:
                if v[0] in coords:
                    c1=coords[v[0]]
                    c2=[c1[0]+int(v[1]),c1[1]+int(v[2])]
                    coords[k]=c2

while True:
    inp=input()
    if inp in coords:
        print("coords:",coords[inp])
    elif inp in unsolved:
        print("unsolved:",unsolved[inp])
    for k,v in unsolved.items():
        for v2 in v:
            if inp in v2 and len(v2)==2:
                print(f"{k} is between {v2}")


print(coords)
print(unsolved)
print(coords['SHOVEL'])
print(coords['X'])
