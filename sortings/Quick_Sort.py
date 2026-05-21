#Quick Sort
#base case
#divide the problem until you get teh base and conquer it
array=[25,36,12,4,5,16,58,54,24,16,9,65,78]
print("The original array:",array)
def quick_sort(array):
    if len(array)<2:
        return array
    else:
        less=[]
        greater=[]
        pivot=array[0]
        for i in range(1,len(array)):
            if array[i]<=pivot:
                less.append(array[i])
            else:
                greater.append(array[i])
        return (quick_sort(less)+[pivot]+quick_sort(greater))
array=quick_sort(array)
print("Sorted Array:",array)
