def binary_search(arr,item):
   min=0
   max=len(arr)-1
   while(min<=max):
        mid=(min+max)//2
        if(arr[mid]==item):
             return mid
        elif(arr[mid]<item):
             min=mid+1
        else:
             max=mid-1
   return -1
arr=[20,30,40,50,60,70]
item=int(input("Enter item in the given array: "))
search=binary_search(arr,item)
if search!=-1:
    print(f"Item {item} is found on the index {search}")
else:
    print(f"Item {item} is not found in the given array")