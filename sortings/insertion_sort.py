import numpy as np
arr=np.array([5,2,4,6,1,3])
print("The original array:",arr)
for j in range(1,len(arr)):
    key=arr[j]
    i=j-1
    while i>=0 and arr[i]>key:
        arr[i+1]=arr[i]
        i=i-1
    arr[i+1]=key
print("Sorted array:",arr)

#User input
import numpy as np
n=int(input("How many elements you want to insert in the array?:"))
temp=[]
arr=np.array([])
for _ in range(n):
    val=int(input("Enter the elements:"))
    '''temp.append(val)'''
    arr=np.append(arr,val)
#arr=np.array(temp)
arr=arr.astype(int)
print("The original array:",arr)
for j in range(1,len(arr)):
    key=arr[j]
    i=j-1
    while i>=0 and arr[i]>key:
        arr[i+1]=arr[i]
        i=i-1
    arr[i+1]=key
print("Sorted array:",arr)
