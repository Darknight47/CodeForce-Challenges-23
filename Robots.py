"""

---------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/670/B -------------------------------------------------

In late autumn evening n robots gathered in the cheerful company of friends. Each robot has a unique identifier — an integer from 1 to 10^9.

At some moment, robots decided to play the game "Snowball". Below there are the rules of this game. First, all robots stand in a row. 
Then the first robot says his identifier. After that the second robot says the identifier of the first robot and then says his own identifier. 
Then the third robot says the identifier of the first robot, then says the identifier of the second robot and after that says his own. 
This process continues from left to right until the n-th robot says his identifier.

Your task is to determine the k-th identifier to be pronounced.

Input
The first line contains two positive integers n and k (1 ≤ n ≤ 100 000, 1 ≤ k ≤ min(2·10^9, n·(n + 1) / 2).

The second line contains the sequence id1, id2, ..., idn (1 ≤ idi ≤ 10^9) — identifiers of roborts. It is guaranteed that all identifiers are different.

Output
Print the k-th pronounced identifier (assume that the numeration starts from 1).

Input:
2 2
1 2

Otput:
1
"""
import math
n, k = map(int, input().split())
arr = list(map(int, input().split()))
turn = math.ceil((-1 + math.sqrt(1 + 8 * k)) / 2)
prev_turn_end = (turn - 1) * turn // 2
index = (k - prev_turn_end) - 1
print(arr[index])