arr=[35,60,87,94,1,5,6]
print("Original Array:",arr)
def find_small(a):
    small_ele=a[0]
    min_index=0
    for i in range(len(a)):
        if small_ele>a[i]:
            small_ele=a[i]
            min_index=i
    return min_index
def selection_sort(arr):
    new_arr=[]
    for i in range(len(arr)):
        small=find_small(arr)
        new_arr.append(arr.pop(small))
    return new_arr
array_sorted=selection_sort(arr)
print("Sorted Array:",array_sorted)