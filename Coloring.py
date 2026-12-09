"""

------------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1584/B ----------------------------------------------

David was given a red checkered rectangle of size n×m. 
But he doesn't like it. So David cuts the original or any other rectangle piece obtained during the cutting into two new pieces along the grid lines. He can do this operation as many times as he wants.

As a result, he will get a set of rectangles. Rectangles 1×1 are forbidden.

David also knows how to paint the cells blue. He wants each rectangle from the resulting set of pieces to be colored such that any pair of adjacent cells by side (from the same piece) have different colors.

What is the minimum number of cells David will have to paint?

Input
The first line contains a single integer t (1 ≤ t ≤ 10^3) — the number of test cases. The next lines contain descriptions of test cases.

The only line of each test case contains two integers n, m (1 ≤ n, m ≤ 3⋅10^4, n ⋅ m ≥ 2).

Output
For each test case print a single integer — the minimum number of cells David will have to paint blue.

Input:
4
1 3
2 2
2 5
3 5

Output:
1
2
4
5
"""
import math

cases = int(input())
for _ in range(cases):
    n, m = map(int, input().split())
    ans = math.ceil( (n * m) / 3)
    print(ans)
    print("------------")