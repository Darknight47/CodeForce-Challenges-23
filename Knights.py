"""

------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2304/A --------------------------------------------

There are n knights in a row. Their strengths, from left to right, are a1,a2,…,an.

While at least two knights remain, choose any two adjacent knights to duel. 
The stronger knight wins. If the knights are equally strong, either one can win. T
he loser leaves the row. The winner gets tired from the duel, so their strength decreases by 1.

In other words, if the two knights have strengths x and y before the duel, a single knight of strength max(x,y)−1 remains in their place after the duel. 
All other knights stay in the same order. A knight's strength can become zero or negative during the process.

What is the maximum possible strength of the last remaining knight?

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 100). The description of the test cases follows.

The first line of each test case contains an integer n (2 ≤ n ≤ 50) — the number of knights.

The second line contains n integers a1,a2,…,an (1 ≤ ai ≤ 10^9) — their initial strengths.

Output
For each test case, print the maximum possible strength of the last remaining knight.

Input:
6
3
10 1 1
3
9 10 9
4
1 5 1 5
5
1 1 2 1 1
2
1 1
6
1 1 5 5 1 1

Output:
9
8
4
0
0
3
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))
    # Check the first and last elements (only 1 side has neighbors)
    ans = max(arr[0] - 1, arr[n - 1] - 1)

    # Check all middle elements (both sides have neighbors)
    for i in range(1, n - 1):
        ans = max(ans, arr[i] - 2)
    print(ans)
    print("---------------")