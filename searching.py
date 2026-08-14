# LINEAR SEARCH IMPLEMENTATION -------------------------------------------------->
# arr = [1,2,3,4,5,6]
# n = int(input("enter the seraching element :"))

# def search_ele(n):
#     for i in range(0,len(arr)):
#         if(arr[i] == n):
#            print("element found")
# search_ele(n)

# BINARY SEARCH IMPLEMENTATION ----------------------------------------------------->
def binary_search(arr,x,st,end):
    for i in range(st,end):
        mid = (st+end)//2
        if arr[mid] == x:
            return mid 
        elif arr[mid] < x:
            st = mid+1
        else :
            end = mid-1
    return -1
arr=[-1,0,4,6,8,12,20]
result = binary_search(arr,6,0,len(arr)-1)
if result != -1 :
    print("Target element found at index "+str(result))
else :
    print("Target element not found")

# QUCIK SORT ------------------------------------------------------------------------->
