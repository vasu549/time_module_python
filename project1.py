# import time as t 
# print(t.time())
# print(t.ctime()) # human reable format 


import time as t 
print(" =============digital clock==================")
while True:
    presenttime=t.strftime("%H:%M:%S %p")
    print(presenttime)
    t.sleep(1)


