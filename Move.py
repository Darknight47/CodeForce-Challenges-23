"""


-------------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/2104/B -----------------------------------

You are given an array a consisting of n integers.

For every integer k from 1 to n, you have to do the following:

choose an arbitrary element of a and move it to the right end of the array (you can choose the last element, then the array won't change);
print the sum of k last elements of a;
move the element you've chosen on the first step to its original position (restore the original array a).
For every k, you choose the element which you move so that the value you print is the maximum possible.

Calculate the value you print for every k.

Input
The first line contains one integer t (1 ≤ t ≤ 10^4) — the number of test cases.

Each test case consists of two lines:

the first line contains one integer n (1 ≤ n ≤ 2⋅10^5);
the second line contains n integers a1,a2,…,an (1 ≤ ai ≤ 10^9).
Additional constraint on the input: the sum of n over all test cases does not exceed 2⋅10^5.

Output
For each test case, print n integers. The i-th of these integers should be equal to the maximum value you can print if k=i.

Input:
4
7
13 5 10 14 8 15 13
6
1000000000 1000000000 1000000000 1000000000 1000000000 1000000000
1
42
2
7 5

Output:
15 28 42 50 63 73 78 
1000000000 2000000000 3000000000 4000000000 5000000000 6000000000 
42 
7 12 
"""
import sys
input = sys.stdin.buffer.readline

cases = int(input())
out = []

for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))
    
    current_sum = sum(arr)
    prefix_max = arr[0]
    results = [current_sum]
    
    for x in arr[1:]:
        if x > prefix_max:
            current_sum -= prefix_max
            prefix_max = x
        else:
            current_sum -= x
        results.append(current_sum)
        
    out.append(" ".join(map(str, reversed(results))))

sys.stdout.write("\n".join(out) + "\n")