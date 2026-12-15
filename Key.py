"""

--------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2293/A ------------------------------------

Peter is typing a password consisting of n lowercase Latin letters. 
His keyboard is broken: exactly once during typing, one of the keys stuck and typed its letter twice in a row instead of once 
(that is, an extra letter equal to its neighbor appeared in the resulting string of length n+1).

You are given the resulting string s of length n+1. 
Determine how many distinct strings could have been Peter's original password before the key stuck.

Input
The first line contains a single integer t (1 ≤ t ≤ 10^4) — the number of test cases.

The first line of each test case contains a single integer n (1 ≤ n ≤ 30) — the length of the original password.

The second line contains a string s of length n+1 consisting of lowercase Latin letters. It is guaranteed that s contains at least two equal adjacent letters.

Output
For each test case, print a single integer — the number of distinct original passwords.

Input:
3
3
abbc
3
aaaa
4
aabbb

Output:
1
1
2
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    s = input().strip()
    count = 0
    in_duplicate_group = False

    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            if not in_duplicate_group:
                count += 1
                in_duplicate_group = True
        else:
            in_duplicate_group = False

    print(count)