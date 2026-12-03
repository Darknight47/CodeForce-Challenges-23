"""

---------------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1802/B ---------------------------------------------

Dasha loves guinea pigs very much. In this regard, she decided to settle as many guinea pigs at home as possible and developed a plan for the next n days. 
Every day, she will either buy a new guinea pig or call a doctor to examine all her pets.

Unfortunately, the store where she was going to buy guinea pigs does not understand them. Therefore, it cannot determine their gender. Dasha can't do it either. The only one who can help is a doctor.

To keep guinea pigs, aviaries are needed. Dasha plans to buy them in the same store. Unfortunately, only one species is sold there — a double aviary. No more than two guinea pigs can live in it.

Since Dasha does not want to cause moral injury to her pets — she will not settle two guinea pigs of different genders in one aviary.

Help Dasha calculate how many aviaries in the worst case you need to buy so that you can be sure that at no moment of time do two guinea pigs of different genders live in the same aviary.

As part of this task, we believe that guinea pigs have only two genders — male and female.

Input
The first line of input data contains one number t (1 ⩽ t ⩽ 10^5) — the number of input data sets.

The first line of each input data set contains one number n (1 ⩽ n ⩽ 10^5) — the number of days Dasha has a plan for.

The next line contains n numbers b1,b2,b3,…,bn (1 ⩽ bi ⩽ 2) — Dasha's plan. If bi=1, then on the i
th day, Dasha will buy a new guinea pig. If bi=2, then on the ith day, a doctor will come to Dasha and help determine the sex of all guinea pigs that Dasha already has.

It is guaranteed that the sum of n for all input data sets does not exceed 10^5.

Output
For each set of input data, output one number — the minimum number of aviaries Dasha needs to buy so that no matter what the genders of the pigs turn out to be, 
we can settle them so that at no point in time do two guinea pigs of different genders live together.

Input:
6
3
1 1 1
3
2 2 2
5
1 1 1 2 1
10
1 2 1 2 1 2 1 2 1 2
20
1 2 1 1 1 1 1 2 1 2 1 2 2 1 1 1 1 1 1 1
20
2 1 1 2 1 1 2 1 2 2 1 1 1 2 2 1 1 1 1 2

Output:
3
0
3
4
12
9
"""
cases = int(input())
for _ in range(cases):
    n = int(input())
    arr = list(map(int, input().split()))
    known = 0
    unknown = 0
    ans = 0
    for num in arr:
        if(num == 1):
            unknown += 1
            known_cages = (known // 2) + 1 if known > 0 else 0
            current_cages = known_cages + unknown
            ans = max(ans, current_cages)
        else:
            known += unknown
            unknown = 0
    print(ans)
    print("------------------")