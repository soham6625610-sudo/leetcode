# LeetCode 1295 - Find Numbers with Even Number of Digits

## Problem
Given an array of integers, count how many numbers contain an even number of digits.

## Approach
1. look through each number in the array .   using for loop idea
2. Convert the number to a string.
3. Count the number of digits using `len()`.
4. Check if the digit count is even using `% 2`.
5. Increase the counter if it is even.

## Time Complexity
O(n)

## Space Complexity
O(1)