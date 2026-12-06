"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/2294/A ---------------------------------------

Yousef has a string s of length n consisting of lowercase English letters.

He can perform the following operation on s any number of times (possibly zero):

Choose an index i (1≤i<|s|) such that si≠si+1, and delete the character si+1 from the string. (After the deletion, the remaining characters concatenate).
Find the minimum possible length of the string s that Yousef can achieve.

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 500). The description of the test cases follows.

The first line of each test case contains a single integer n (1 ≤ n ≤ 100) — the length of the string s.

The second line of each test case contains a string s of length n consisting of lowercase English letters.

Output
For each test case, output a single integer — the minimum possible length of the string s.

Input:
5
3
aba
4
abaa
5
aabac
4
aaaa
6
zzxyzz

Output:
1
1
2
4
2
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    s = input().strip()
    ans = 1
    for i in range(1, n):
        if(s[i] == s[0]):
            ans += 1
        else:
            break
    print(ans)