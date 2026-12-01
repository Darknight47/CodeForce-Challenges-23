"""

---------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/389/A -------------------------------------------

Fox Ciel is playing a game with numbers now.

Ciel has n positive integers: x1, x2, ..., xn. She can do the following operation as many times as needed: select two different indexes i and j such that xi > xj hold, and then apply assignment xi = xi - xj. 
The goal is to make the sum of all numbers as small as possible.

Please help Ciel to find this minimal sum.

Input
The first line contains an integer n (2 ≤ n ≤ 100). Then the second line contains n integers: x1, x2, ..., xn (1 ≤ xi ≤ 100).

Output
Output a single integer — the required minimal sum.

Input:
2
1 2

Output:
2
"""
import math
n = int(input())
arr = list(map(int, input().split()))
diff = math.gcd(*arr)
print(diff * n)