# Bubble Sort Recursive in Python
def bubble_sort(arr,n):
    if n<=1:
        return
    for i in range(n-1):
        if arr[i]>arr[i+1]:
            temp=arr[i]
            arr[i]=arr[i+1]
            arr[i+1]=temp
    bubble_sort(arr,n-1)
arr=[]
n=int(input("Enter the number of elements in the array: "))
for i in range(n):
    element=int(input(f"Enter the element in index {i}: "))
    arr.append(element)
bubble_sort(arr,n)
print("Sorted array: \n")
for num in arr:
    print(num,end="\t")
print("\n")