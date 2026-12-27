"""

--------------------------------------- Link for the challenge: https://codeforces.com/problemset/problem/1215/A --------------------------------------------

The final match of the Berland Football Cup has been held recently. The referee has shown n yellow cards throughout the match. 
At the beginning of the match there were a1 players in the first team and a2 players in the second team.

The rules of sending players off the game are a bit different in Berland football. 
If a player from the first team receives k1 yellow cards throughout the match, he can no longer participate in the match — he's sent off. 
And if a player from the second team receives k2 yellow cards, he's sent off. 
After a player leaves the match, he can no longer receive any yellow cards. Each of n yellow cards was shown to exactly one player. 
Even if all players from one team (or even from both teams) leave the match, the game still continues.

The referee has lost his records on who has received each yellow card. Help him to determine the minimum and the maximum number of players that could have been thrown out of the game.

Input
The first line contains one integer a1 (1≤a1≤1000) — the number of players in the first team.

The second line contains one integer a2 (1≤a2≤1000) — the number of players in the second team.

The third line contains one integer k1 (1≤k1≤1000) — the maximum number of yellow cards a player from the first team can receive (after receiving that many yellow cards, he leaves the game).

The fourth line contains one integer k2 (1≤k2≤1000) — the maximum number of yellow cards a player from the second team can receive (after receiving that many yellow cards, he leaves the game).

The fifth line contains one integer n (1≤n≤a1⋅k1+a2⋅k2) — the number of yellow cards that have been shown during the match.

Output
Print two integers — the minimum and the maximum number of players that could have been thrown out of the game.

Input:
2
3
5
1
8

Output:
0 4
"""
a_players = int(input())
b_players = int(input())
a_yellows = int(input())
b_yellows = int(input())
total_cards = int(input())
team_a = [a_players, a_yellows]
team_b = [b_players, b_yellows]

if(a_yellows > b_yellows):
    team_a, team_b = team_b, team_a

# --- Maximum Sent Off
could_sent_off_a = total_cards // team_a[1]
a_sent_off = min(could_sent_off_a, team_a[0])
left_overs_max = total_cards -  (a_sent_off * team_a[1])
could_sent_off_b = left_overs_max // team_b[1]
b_sent_off = min(could_sent_off_b, team_b[0])
maximum_sent_off = b_sent_off + a_sent_off

# --- Minimum Sent Off
b_absorb_limit = team_b[0] * (team_b[1] - 1)
a_absorb_limit = team_a[0] * (team_a[1] - 1)
safety_capacity = b_absorb_limit + a_absorb_limit
minimum_sent_off = max((total_cards - safety_capacity), 0)
print(minimum_sent_off, maximum_sent_off)
print("-----------------------")