import json

with open(f"fsp.json") as file:
   fsp = json.load(file)

print(fsp)

frame = 0
while len(fsp) < 15:
   fsp.append({
      f"{frame}":frame
   })
   frame +=1

with open("fsp.json","w") as file:
    json.dump(fsp,file)