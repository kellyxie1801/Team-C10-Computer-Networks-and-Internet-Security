import json

def converting(keylist: list[str]) -> None:
    for k in keylist:
        print(parse[k])

line = input()

parse = json.loads(line)

keylist=[]
for i in range(10000):
    key = input()
    if(key in parse):
        keylist.append(key)
    else:
        break

converting(keylist)