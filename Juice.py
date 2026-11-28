"""

---------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2292/B --------------------------------------

After making the sweet toast, Sunny and Aubrey turned their attention to the grapefruits that Sunny had brought for their picnic.

They have n grapefruits in total. The i-th grapefruit has a taste value of ai.

They can enjoy the grapefruits in two ways:

eat the i-th grapefruit fresh and gain ai joy points;
make a glass of juice from any k grapefruits and drink it to gain p joy points.
Each grapefruit can be used only once: either eaten fresh or used to make a glass of juice. They can make any number of glasses of juice.

What is the maximum total number of joy points they can gain?

Input
Each test consists of multiple test cases. The first line contains an integer t (1 ≤ t ≤ 10^4) — the number of test cases. The description of the test cases follows.

The first line of each test case contains three integers n, k, and p (1 ≤ n ≤ 2⋅10^5, 1 ≤ k ≤ n, 1 ≤ p ≤ 10^9) — the number of grapefruits, the number of fruits per glass of juice, and the joy points for a glass of juice.

The second line contains n integers a1,a2,…,an (1 ≤ ai ≤ 10^9) — the taste ratings of the grapefruits.

The sum of n over all test cases does not exceed 2⋅10^5.

Output
For each test case, print a single integer — the maximum possible total joy.

The answer may not fit into a 32-bit signed integer.

Input:
7
4 2 10
3 1 4 2
3 3 100
10 20 30
3 1 5
2 3 1
4 2 5
3 1 1 1
3 2 10
9 1 2
2 2 4
8 7
4 2 5
1 1 9 9


Output:
20
100
15
10
19
15
23
"""
cases = int(input())
for _ in range(cases):
    n, k, p = map(int, input().split())
    arr = sorted(list(map(int, input().split())))

    total_sum = 0
    temp_sum = 0
    count = 0

    for num in arr:
        temp_sum += num
        count += 1

        if temp_sum >= p:
            total_sum += temp_sum
            temp_sum = 0
            count = 0
        elif count == k:
            total_sum += p
            temp_sum = 0
            count = 0

    total_sum += temp_sum
    print(total_sum)
    print("-----------------")