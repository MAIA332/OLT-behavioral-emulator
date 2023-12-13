import json

with open(f"fsp.json") as file:
   fsp = json.load(file)

print(fsp)

frame = 0
while len(fsp) < 15:
   fsp.append({
      f"{frame}"
   })
   frame +=1

""" for i in fsp:
   slot = 0
   while slot < 15:
      i[0]={f"{slot}":slot}
      slot+=1
"""

with open("fsp.json","w") as file:
    json.dump(fsp,file)