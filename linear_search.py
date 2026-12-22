def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
    return -1
arr=[1,2,3,4,5,6,7,8,9,10]
key=int(input("Enter the value to check in given array: "))
search=linear_search(arr,key)
if search!=-1:
    print(f"{key} is found at the index {search}")
else:
    print(f"{key} is not found in the given array")
'''for i in range(len(arr)):
    if arr[i]==key:
        print(f"{key} is found at the index {i} and position {i+1}")
    else
        print(f"{key} is not found in the given array")'''