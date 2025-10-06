from collections import deque

def maxSlidingWindow(nums, k):
    d = deque()
    result = []

    for i in range(len(nums)):
        # Remove indices outside the current window
        if d and d[0] == i - k:
            d.popleft()

        # Remove elements smaller than the current element from the back
        while d and nums[d[-1]] < nums[i]:
            d.pop()

        d.append(i)

        # Starting to add max elements to result once the first window is complete
        if i >= k - 1:
            result.append(nums[d[0]])

    return result
