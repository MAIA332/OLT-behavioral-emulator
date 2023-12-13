import json

with open(f"fsp.json") as file:
   fsp = json.load(file)

print(fsp)

while len(fsp) < 15:
   frame = 0
   fsp.append({
      frame
   })
   frame +=1

with open("fsp.json","w") as file:
    json.dump(frame,file)