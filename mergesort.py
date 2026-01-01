def mergeLists(lst1, lst2):
    n1 = len(lst1)
    n2 = len(lst2)
    if n1 == 0:
        return list(lst2)
    elif n2 == 0:
        return list(lst1)
    else:
        output_lst = []
        i1 = 0
        i2 = 0
        while (i1 < n1 or i2 < n2):
            if i1 < n1 and i2 < n2:
                if (lst1[i1] <= lst2[i2]): # lst[i1] is the smaller elt
                    output_lst.append(lst1[i1]) # append to end of output list
                    i1+=1
                else:
                    output_lst.append(lst2[i2])
                    i2+=1 
            elif i1 < n1: #run past the end of lst2
                output_lst.append(lst1[i1]) # append lst1 to end of output list
                i1 = i1 + 1
            else:
                output_lst.append(lst2[i2]) # append lst2 to end of output list
                i2 = i2 + 1
        return output_lst

lst = mergeLists([0,2],[1,3,6])
print('lst: %s' % str(lst))
assert lst == [0, 1, 2, 3, 6]
