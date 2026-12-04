
import re
from collections import defaultdict
with open("input.txt") as ifile:
    lines=[line.strip() for line in ifile.readlines()]

locs=defaultdict(list)
for y,line in enumerate(lines):
    for res in re.finditer("#",line):
        locs[y].append(res.start())
print(locs)
#part1
squares=0
for z,y in enumerate(list(locs.keys())[:-1]):
    current_xs = locs[y] #[0, 2, 4]
    for i,current_x in enumerate(current_xs[:-1]):
        for j,next_x in enumerate(current_xs[i+1:]):
            for w,next_y in enumerate(list(locs.keys())[z+1:]):
                if (current_x in locs[next_y]) and (next_x in locs[next_y]) and (next_x - current_x == next_y-y): # Note: I realized late that it had to be square, not rectangle, could have saves some loops
                    #print(y,current_x,next_y,next_x)
                    squares+=1
print("Part 1:",squares)

#part2
squares=0
for y,line in enumerate(lines[:-1]):
    for x,symbol in enumerate(line[:-1]):
        if symbol=="#":
            for y2,line2 in enumerate(lines[y:]):
                for x2, symbol2 in enumerate(line2[x+1:]):
                    if symbol2=="#":
                        #possible corner! now calculate the other necessary corners from this!
                        c1=(y,x)
                        c2=(y+y2,x+x2+1)
                        c3=(y+x2+1,x-y2)
                        c4=(y+y2+x2+1,x+x2+1-y2)
                        #print(c1,c2,c3,c4)
                        if c3[1] in locs[c3[0]] and c4[1] in locs[c4[0]]:
                            squares+=1
print("Part 2:",squares)
