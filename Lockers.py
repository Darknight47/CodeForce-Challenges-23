"""

---------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2295/A ----------------------------------------------

Dima came to a gym, where he is offered to choose one of the n keys to available lockers. The key with the number i written on it opens the locker with number ai. 
Each key opens exactly one locker, and each locker has at most one key.

The lockers are arranged in blocks of three: white, blue, white. For example, consider the first 6 lockers: 
locker 1 is white, locker 2 is blue, locker 3 is white, locker 4 is white again, locker 5 is blue, and locker 6 is white. 
Help Dima choose the key that opens the white locker with the smallest number.

If none of the offered keys opens a white locker, output −1.

Input
Each test contains multiple test cases. The first line contains a single integer t (1 ≤ t ≤ 10^4) — the number of test cases. The description of the test cases follows.

The first line of each test case contains an integer n (1 ≤ n ≤ 5) — the number of offered keys .

The second line of each test case contains n integers a1,a2…,an (1 ≤ ai ≤ 15) — the numbers of the lockers opened by the corresponding keys .

Output
Output the minimum number of a white locker that can be opened by one of the offered keys. If there is no key to a white locker, output −1.

Input:
4
5
5 3 4 1 2
1
1
3
2 5 8
3
9 10 15

Output:
1
1
-1
9
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = sorted(list(map(int, input().split())))
    found = False   
    for num in arr:
        if(num != 2 and num != 5 and num != 8 and num != 11 and num != 14):
            found = True
            print(num)
            break
    if(not found):
        print(-1)