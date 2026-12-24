"""

-------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2305/A ----------------------------------

Tanya sets an alarm so she won't sleep through midnight on New Year's Eve. The first ring is scheduled for minute a.

The quiet hour lasts from minute l to minute r, inclusive. If a ring is scheduled for any of these minutes, it is postponed until minute r+1.

Only when the alarm actually rings does it schedule the next ring for exactly d minutes later.

Minute numbers keep increasing, even after midnight. At what minute will the alarm ring for the k-th time?

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 10^3). The description of the test cases follows.

The only line of each test case contains five integers a, d, l, r, and k (0 ≤ a ≤ 1000, 1 ≤ d ≤ 100, 0 ≤ l ≤ r ≤ 1000, 1 ≤ k ≤ 100). 
Here, a and d are the alarm settings, l and r are the first and last minutes of the quiet hour, and k is the ring number.

Output
For each test case, print the minute when the alarm rings for the k-th time.

Input:
7
2 3 5 8 4
4 2 3 5 3
1 10 3 5 3
0 1 0 0 1
7 2 1 5 2
2 3 1 3 2
0 1 0 1000 1

Output:
15
10
21
1
9
7
1001
"""
import math
cases = int(input())
for _ in range(cases):
    a, d, l, r, k = map(int, input().split())
    ans = 0
    if(l <= a and a <= r):
        ans = (r + 1) + (k - 1) * d
    elif(a > r):
        ans = a + (k - 1) * d
    else:
        jumps = math.ceil((l - a) / d)
        if(jumps >= k):
            ans = a + (k - 1) * d
        else:
            pos = a + jumps * d
            if(pos <= r):
                ans = r + 1 + (k - jumps - 1) * d
            else:
                ans = a + (k - 1) * d
    print(ans)
    print("---------------------")