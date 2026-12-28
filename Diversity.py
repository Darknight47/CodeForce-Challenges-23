"""

------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/844/A ---------------------------------------

Calculate the minimum number of characters you need to change in the string s, so that it contains at least k different letters, or print that it is impossible.

String s consists only of lowercase Latin letters, and it is allowed to change characters only to lowercase Latin letters too.

Input
First line of input contains string s, consisting only of lowercase Latin letters (1 ≤ |s| ≤ 1000, |s| denotes the length of s).

Second line of input contains integer k (1 ≤ k ≤ 26).

Output
Print single line with a minimum number of necessary changes, or the word «impossible» (without quotes) if it is impossible.

Input:
yandex
6

Output:
0
"""
s = input()
k = int(input())
if(len(s) < k):
    print("impossible")
else:
    temp_s = set(s)
    if(len(temp_s) >= k):
        print(0)
    else:
        print(abs(len(temp_s) - k))