# Bubble Sort Iterative in Python
def bubble_sort(arr,n):
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp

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