def merge_sort(arr):
    if(len(arr)<=1):
        return arr
    mid=(len(arr)//2)
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    return merge(left,right)
def merge(left,right):
    new_arr=[]
    i=j=0
    while (i<len(left) and j<len(right)):
        if (left[i]<right[j]):
            new_arr.append(left[i])
            i+=1
        else:
            new_arr.append(right[j])
            j+=1
    new_arr.extend(left[i:])
    new_arr.extend(right[j:])
    return new_arr
if __name__=="__main__":
    arr=list(map(int, input("Enter element in array: ").split()))
    print("Sorted array: ",merge_sort(arr))
    
