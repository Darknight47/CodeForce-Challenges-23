"""

---------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2292/A ---------------------------------

Sunny and Aubrey decided to spend the day together and have a picnic. 
They started their morning by preparing a dessert and baked a large, round sweet toast, pre-cut into l equal slices numbered from 0 to l−1 in clockwise order.

The friends decided to decorate it with fresh berries:

Aubrey is in charge of strawberries. She places one berry every a slices, starting from slice 0 (that is, at positions 0,amodl,2amodl,…), until she returns to an already visited slice.
Sunny is in charge of blueberries. He places one berry every b slices, starting from slice 0 (that is, at positions 0,bmodl,2bmodl,…), until his placement cycle repeats as well.
A slice of toast is considered ideal if it ends up with both a strawberry and a blueberry on it. Count the total number of ideal slices on the toast.

Input
Each test consists of multiple test cases. The first line contains an integer t (1 ≤ t ≤ 10^4) — the number of test cases. The description of the test cases follows.

Each of the next t lines contains three integers l, a, and b (2 ≤ l ≤ 22, 1 ≤ a, b ≤ 21) — the number of slices in the toast and the steps with which Aubrey and Sunny place their berries.

Output
For each test case, print a single integer — the number of ideal slices on the toast.

Input:
5
6 2 3
10 4 7
5 1 1
4 10 21
15 20 8


Output:
1
5
5
2
3
"""
cases = int(input())
for _ in range(cases):
    l, a, b = map(int, input().split())
    straws = set()
    blues = set()
    for i in range(1, l + 1):
        ts = (i * a) % l
        straws.add(ts)
        tb = (i * b) % l
        blues.add(tb)
    print(len(straws & blues))
    print("------------")