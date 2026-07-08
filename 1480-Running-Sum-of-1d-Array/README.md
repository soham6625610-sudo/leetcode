# LeetCode 1480 - Running Sum of 1d Array

## Problem

Given an array of integers `nums`, return the running sum of the array.

A running sum is calculated as:

runningSum[i] = nums[0] + nums[1] + ... + nums[i]

---

## Example

### Input

```text
nums = [1,2,3,4]
```

### Output

```text
[1,3,6,10]
```

---

## Approach

1. Start from the second element (index 1).
2. Add the previous running sum to the current element.
3. Store the result back into the same array.
4. Continue until the end of the array.
5. Return the modified array.

---

## Python Solution

```python
class Solution:
    def runningSum(self, nums):
        for i in range(1, len(nums)):
            nums[i] = nums[i] + nums[i-1]

        return nums
```

---

## Time Complexity

**O(n)**

- We visit each element exactly once.

---

## Space Complexity

**O(1)**

- We modify the original array.
- No extra array is created.

---

## Concepts Practiced

- Arrays (Lists)
- Indexing
- for loop
- range()
- len()
- In-place array modification


