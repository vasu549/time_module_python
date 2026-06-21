# stop watch 
2
import time as t
print("=============stop watch==================")
start=input("enter to start the stop watch :")
start=t.time()
end=input("enter to stop the stop watch:")
end=t.time()

result=end-start
print('the time taken is :',result)

