def liner_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
arr = [10, 25, 37, 43, 50]
print(liner_search(arr, 37))

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

numbers = [10, 11, 12, 13, 14, 15]
target = 11
result = binary_search(numbers, target)
if result != -1:
    print(f"Element found at index: {result}")
else:
    print(f"Element  not found in the array.")
 