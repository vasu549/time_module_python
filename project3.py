# countdown timer 
import time as t 

print("=============countdown timer==================")
time=int(input("Enter the time in second :"))

for i in  range(time,0,-1):
    print(i)
    t.sleep(1)
print("Time is up please wake up ")

