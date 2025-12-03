'''
Given a list of integers, return the highest and lowest numbers in
the array (without using min() or max()).

Some example inputs and outputs would look like the below:
a. [2, 4, 1, 0, 2, -1] should return the array [-1, 4]
b. [20, 50, 12, 6, 14, 8] should return the array [6, 50]
c. [100, -100] should return the array [-100, 100]
'''


def maxmin(arr):
    minimum = arr[0]
    maximum = arr[0]

    # In case an array only has one entry
    if len(arr) == 1:
        maxmin_arr = [minimum, maximum]
        return maxmin_arr
    # For all other arrays with length > 1
    for i in range(1, len(arr)):
        if arr[i] < minimum:
            minimum = arr[i]
        elif arr[i] > maximum:
            maximum = arr[i]

    maxmin_arr = [minimum, maximum]
    print(maxmin_arr)  # For our test cases
    return maxmin_arr


# Test cases
maxmin([2, 4, 1, 0, 2, -1])
maxmin([20, 50, 12, 6, 14, 8])
maxmin([100, -100])
