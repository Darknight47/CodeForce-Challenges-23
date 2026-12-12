"""

------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/2295/B ----------------------------------------------

You have a monkey and n boxes numbered by natural numbers from 1 to n. 
The i-th box contains pi bananas. The array p is a permutation∗. Initially, the monkey stands in front of the 1-st box.

While there is at least one banana in some box, the following happens:

The monkey chooses the box j that contains the maximum number of bananas and goes to it. If it was standing in front of box i, the monkey travels |i−j| units of distance.
The monkey eats all bananas in box j. The number of bananas in this box becomes 0.
The process repeats if there is at least one box with a nonzero number of bananas.
You want to find the total distance the monkey will travel.

∗ A permutation of length n is an array consisting of n distinct integers from 1 to n in arbitrary order. 
For example, [2,3,1,5,4] is a permutation, but [1,2,2] is not a permutation (2 appears twice in the array), and [1,3,4] is also not a permutation (n=3 but there is 4 in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 10^4). The description of the test cases follows.

The first line of each test case contains one integer n (1 ≤ n ≤ 2⋅10^5) — the number of boxes with bananas.

The second line of each test case contains n integers p1,p2,…,pn (1 ≤ pi ≤ n) — how many bananas are in each box. It is guaranteed that pi form a permutation.

It is guaranteed that the sum of n over all test cases does not exceed 2⋅10^5.

Output
For each test case, output one integer — the total distance the monkey will travel.

Input:
3
3
3 1 2
4
4 3 2 1
5
1 2 3 4 5

Output:
3
3
8
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))

    pos = [0] * (n + 1)
    for idx, val in enumerate(arr, start=1):
        pos[val] = idx
        
    current_pos = 1
    total_distance = 0
    
    for target in range(n, 0, -1):
        next_pos = pos[target]
        total_distance += abs(next_pos - current_pos)
        current_pos = next_pos
        
    print(total_distance)