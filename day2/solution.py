path=list("orbvbrvbovbrbvrbbvgbrroogroogbvrgrvgvbvobboovbobbogbgrrvrgrvbogvgbgvbobvrobrvggbrvvbovbvbvvrvovvgrvrgrgoovvgrogbvogvgbbvovgggrvgvgggogovvgoorvgovvvvgrvbgggorbgogbovovvggvgorvvvorbrbrrbbgogggboroggrrgbvrrrbovvrvggvbovgrrrvvovgoovvobovggrrvbvobbvrvggvbovbvgogbrrorogrbrvvgrvgoborbbroogogovvovvoogovbrrovvbobrvgvooovgvvobrovgvgvvbvgvbrbvvbrorvogbbrrgbbbgrbbgvggobrvbbboggororvvgbobvvoogbrgrogrrrvorvgborvbobvvrbbbrgbbrbvbvgbvvvggorvgrvrbgorogrvvrbvvogbobggvgvgrvggoogggvgvvrvbgvvgbvovvrbbrvggbbvvgbgbgoorgobbvbobrorvobvovvvrrgovrgvvbgggrrrggbgrgrrggvorvgvovobrgbvgrgggbvvogbgoovbgbgrbgvgrvbvrvvovvrvoborovvrrbvvgobbrborvogrvbbrgbrbrbrbbbgbbovvrbvgvvobgboogrrgvogrvoorvobgroovrrgrobvvgovbvovggrovovgvvbggrvrrgvgbbrvrbvrogbrgbvoovvbovovbrvrrororvvbbvrvbgvvgobbgvovvbvbogvvrrrvbbvvgvbrgborgrvrboovvgbvbrvbrvorrrorrrvvobovbobobrbbbgbgvgggbrgvrrvggrogvbgvbrrvbrbobrrvrgogooggovovvrrrobvgrgooggvgogrrooovgrovgvrbgvogovgvogorobogvgrrogbgvgovbvbbvbgbbvvgoovvvgrgvgbvoborrorvbbvbvgbvvogboogogvobgggroogro")
#path=list("groovyyoyo")

pathway=list("roygbvroygbv")

distances={}
for i,j in enumerate(pathway):
    if j in distances:
        continue
    distances[j]={}
    for x,y in enumerate(pathway[i+1:]):
        if y in distances[j]:
            continue
        distances[j][y]=x+1
#print(distances)

dist=0
current=path[0]
dist+=distances["r"][current]

for p in path[1:]:
    dist+=distances[current][p]
    current=p
print("p1: ",dist)


#p2
options=["r","o","y","g","b","v"]
counts={}
for o in options:
    counts[o]=path.count(o)
new_path=["r"]*counts["r"]+["v"]*counts["v"]+["b"]*counts["b"]+["g"]*counts["g"]+["y"]*counts["y"]+["o"]*counts["o"]
print("".join(new_path))

dist=0
current=new_path[0]
dist+=distances["r"][current]

for p in new_path[1:]:
    dist+=distances[current][p]
    current=p
print("p2: ",dist)
