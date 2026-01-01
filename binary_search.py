def binarySearchHelper(lst, elt, left, right):
    n = len(lst)
    if (left > right):
        return None 
    else: 
        mid = (left + right)//2 
        if lst[mid] == elt: 
            return mid
        elif lst[mid] < elt: 
            return binarySearchHelper(lst, elt, mid+1, right)
        else: # lst[mid] > elt
            return binarySearchHelper(lst, elt, left, mid-1)
def binarySearch(lst, elt):
    n = len(lst)
    if (elt < lst[0] or elt > lst[n-1]):
        return None
    else:# lst[0] <= elt <= lst[n-1]
        return binarySearchHelper(lst, elt, 0, n-1)   
print("Searching for 5 in list [1, 3, 4, 6, 8, 9, 10, 11, 12, 15]")
print(binarySearch([1, 3, 4, 6, 8, 9,10, 11, 12, 15], 5))

print("Searching for 6 in list [1, 3, 4, 6, 8, 9, 10, 11, 12, 15]")
print(binarySearch([1, 3, 4, 6, 8, 9,10, 11, 12, 15], 6))

#using loop

def binSearch(lst, elt):
    n = len(lst)
    if (elt < lst[0] or elt > lst[n-1]):
        return None
    else:
        left = 0
        right = n - 1
        while (left <= right):
            mid = (left + right)//2 
            if lst[mid] == elt: 
                return mid 
            elif lst[mid] < elt:  
                left = mid + 1
            else: # lst[mid] > elt
                right = mid - 1 
        return None
print("Searching for 10 in list [1, 3, 4, 6, 8, 9, 10, 11, 12, 15]")
print(binSearch([1, 3, 4, 6, 8, 9,10, 11, 12, 15], 10))

print("Searching for 1 in list [1, 3, 4, 6, 8, 9, 10, 11, 12, 15]")
print(binSearch([1, 3, 4, 6, 8, 9,10, 11, 12, 15], 1))