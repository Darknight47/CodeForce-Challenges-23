"""

------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1896/B ---------------------------------------

You are given a string s of length n consisting of characters A and B. You are allowed to do the following operation:

Choose an index 1≤i≤n−1 such that si=A and si+1=B. Then, swap si and si+1.
You are only allowed to do the operation at most once for each index 1≤i≤n−1. 
However, you can do it in any order you want. Find the maximum number of operations that you can carry out.

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 1000). Description of the test cases follows.

The first line of each test case contains a single integer n (2 ≤ n ≤ 2⋅10^5) — the length of string s.

The second line of each test case contains the string s (si=A or si=B).

It is guaranteed that the sum of n over all test cases does not exceed 2⋅10^5.

Output
For each test case, print a single integer containing the maximum number of operations that you can carry out.

Input:
3
2
AB
4
BBBA
4
AABB

Output:
1
0
3
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    s = input().strip()
    first_a = s.find('A')
    last_b = s.rfind('B') 
    # If 'A' or 'B' doesn't exist, or all 'B's come before all 'A's
    if first_a == -1 or last_b == -1 or first_a >= last_b:
        print(0)
    else:
        print(last_b - first_a)