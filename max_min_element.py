def max_min_element(arr):
    max_element=arr[0]
    min_element=arr[0]
    for i in range(len(arr)):
        if arr[i]>max_element:
            max_element=arr[i]
        elif arr[i]<min_element:
            min_element=arr[i]
    return max_element,min_element
print(max_min_element([1,2,3,4,5]))