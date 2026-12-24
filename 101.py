"""

---------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2259/C ----------------------------------------

The score of an array b of length m is defined as the maximum length of a subarray of b such that the first and last elements of the subarray are equal to 1 and all other elements in the subarray are equal to 0. 
Formally, the score of b is equal to the maximum integer k for which there exists an index i such that:

1≤i≤m−k+1
bi=bi+k−1=1
bi+1=bi+2=…=bi+k−2=0

If there is no subarray meeting the requirements, the score of b is 0.

You are given an array a1,a2,…,an, such that each element is equal to one of −1, 0, or 1. 
Replace each −1 with either a 0 or 1 such that the score of a is maximal over all possible ways to replace the −1s in a.

Input
The first line of each input contains t (1 ≤ t ≤ 10^4) — the number of test cases.

The first line of each test case contains n (1 ≤ n ≤ 2⋅10^5) — the length of a.

The second line of each test case contains a1,a2,…,an (ai∈{−1,0,1}) — the array a.

It is guaranteed that the sum of n over all test cases does not exceed 2⋅10^5.

Output
For each test case, output n space separated integers representing a after the −1s were replaced with 0s or 1s. If there are multiple possible solutions, output any.

Input:
10
6
1 0 -1 0 0 1
7
0 -1 0 0 1 0 1
5
-1 0 0 -1 0
4
0 0 0 0
1
-1
6
1 0 1 0 0 -1
7
0 1 0 0 0 1 0
6
-1 -1 -1 -1 -1 -1
7
-1 0 1 -1 0 0 1
3
-1 0 0

Output:
1 0 0 0 0 1
0 1 0 0 1 0 1
1 0 0 1 0
0 0 0 0
1
1 0 1 0 0 1
0 1 0 0 0 1 0
1 0 0 0 0 1
0 0 1 0 0 0 1
1 0 0
"""
def transform(vec):
    n = len(vec)
    
    for i in range(n):
        if vec[i] == -1:
            vec[i] = 1
        if vec[i] == 1:
            break
            
    for i in range(n - 1, -1, -1):
        if vec[i] == -1:
            vec[i] = 1
        if vec[i] == 1:
            break
            
    return [max(x, 0) for x in vec]

cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))
    ans = transform(arr)
    print(*ans)
    print("-----------------")