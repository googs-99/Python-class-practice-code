from mcrcon import MCRcon
import re
import math
with MCRcon("192.168.0.180", "MyPassHere") as mcr:
#asks how many players on server
    resp = mcr.command("list")
    print(resp)
    
#calc positions
    raw = mcr.command("data get entity goog_99 Pos")
    print(f'raw is {raw}\n')
    nums = re.findall(r"[-\d\.]+", raw)
    print(f'nums is {nums}\n\n')
    extra, x,y,z = map(float, nums)
    print(extra, x, y, z)
    
    xi, yi, zi = int(x), int(y), int(z)
    
    print(f'should be my coords{xi}, {yi}, {zi}\n\n')
#working blockplacement
    placeblock = mcr.command(f"setblock {xi} {yi} {zi} minecraft:dirt")
    print(placeblock)
    
#messing with coords for block place
    zi += 3
    xi += 3
    placeblock2 = mcr.command(f"setblock {xi} {yi} {zi} minecraft:stone")
    print(placeblock2)
#working rotation calc    
    rot = mcr.command("data get entity goog_99 Rotation")
    print(f'Rotation {rot}')
    rotnums = re.findall(r"[-\d\.]+", rot)
    yaw = float(nums[0])
    pitch = float(nums[1])
    print(f"Yaw is {yaw}")
    print(f"Pitch is {pitch}")
    
    
#trying raycast(partially works)  
   ## Player = "goog_99"
   # ex = x
    #ey = y + 1.62
    #ez = z
    
   #yaw_rad = math.radians(yaw)
    #pitch_rad = math.radians(pitch)
    
    
    #dx = -math.sin(yaw_rad) * math.cos(pitch_rad)
    #dy = -math.sin(pitch_rad)
    #dz = math.cos(yaw_rad) * math.cos(pitch_rad)
    
    #max_dist = 5
    #step = 0.1
    
    #hit = None
    
    #for i in range(int(max_dist / step)):
        #x = ex + dx * (i * step)
        #y = ey + dy * (i * step)
        #z = ez + dz * (i * step)
        
        #bx, by, bz = int(x), int(y), int(z)
        
        #result = mcr.command(f"execute if block {bx} {by} {bz} air run say air")
        #if "air" not in result:
           # hit = (bx, by, bz)
           # break
    #print("Targeted block: ", hit)
    #print(mcr.command("data get entity goog_99 Pose"))
    
    
#     print("data get entity goog_99")