"""

----------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2300/A ----------------------------------------

Mia only likes blue candies. Unfortunately, her candy machine seems to be malfunctioning.

There are n candies arranged in a row, numbered from 1 to n from left to right. Each candy is either red or blue. Their initial colors are described by a string s of length n:

If si= R, candy i is red.
If si= B, candy i is blue.
In one operation, Mia chooses two candies that are currently adjacent and replaces them with one new candy:

If both chosen candies are blue, the new candy is red.
Otherwise, the new candy is blue.
The chosen pair is merged into a single candy of the resulting color. The relative order of all other candies remains unchanged.

Mia may perform any number of operations, possibly zero, and may stop at any time. She wants all remaining candies to be blue.

Determine the maximum number of candies she can have left. It can be shown that this is always possible.

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 100). The description of the test cases follows.

The first line of each test case contains a single integer n (2 ≤ n ≤ 100) — the initial number of candies.

The second line of each test case contains a string s of length n, consisting only of R and B, describing the initial colors.

Output
For each test case, print a single integer — the maximum possible number of remaining candies if all of them must be blue.

Input:
8
2
BB
2
RB
4
BBBB
2
RR
3
RRB
3
RBR
5
RRRRR
8
RRRBBRRB

Output:
2
1
4
1
2
1
2
5
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    s = input()
    b_count = 0
    i = 0
    
    while i < n:
        if s[i] == 'B':
            b_count += 1
            i += 1
        elif i + 1 < n and s[i + 1] == 'R':
            # Found 'RR', count as 1 'B' and skip both characters
            b_count += 1
            i += 2
        else:
            # Single isolated 'R' that cannot merge
            i += 1
            
    print(b_count)
    print("-------------------")