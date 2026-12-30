"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/2301/A ------------------------------------

Daniel has written n distinct positive integers a1,a2,…,an on the board.

Daniel may perform a sequence of operations. 
In each operation, he chooses two integers x and y such that x, y, and x+y are all currently written on the board. He then erases x+y from the board. 
Note that Daniel is allowed to choose the same integer for both x and y, even though it appears only once on the board.

For example, if the integers 2, 4, and 6 are written on the board, Daniel may first choose x=2 and y=4 to erase 6. 
He may then choose x=y=2 to erase 4
.

Daniel doesn't like integers, so he wants to erase as many of them as possible. How many integers can he erase if he performs the operations optimally?

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 100). The description of the test cases follows.

The first line of each test case contains a single integer n (1 ≤ n ≤ 30) — the number of integers initially on the board.

The second line of each test case contains n integers a1,a2,…,an (1 ≤ a1 < a2 < … < an ≤ 100) — the integers on the board, given in strictly increasing order.

Output
For each test case, output a single integer — the maximum number of integers Daniel can erase.

Input:
9
2
10 20
1
67
5
2 4 5 7 9
5
1 4 5 7 8
3
3 6 9
5
2 3 6 8 11
6
1 2 6 11 12 13
6
3 4 6 8 10 12
10
4 5 6 7 9 10 12 13 14 19

Output:
1
0
3
2
2
3
3
4
6
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))
    temp_set = set(arr)
    ans = 0

    for target in arr:
        for x in arr:
            complement = target - x
            if complement in temp_set:
                ans += 1
                break
    print(ans)
    print("------------------------")