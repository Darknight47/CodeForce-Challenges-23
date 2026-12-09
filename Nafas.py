"""

------------------------------------------------ Link for the challenge: https://codeforces.com/problemset/problem/535/A ----------------------------------------------

Today Tavas got his test result as an integer score and he wants to share it with his girlfriend, Nafas.

His phone operating system is Tavdroid, and its keyboard doesn't have any digits! He wants to share his score with Nafas via text, so he has no choice but to send this number using words.


He ate coffee mix without water again, so right now he's really messed up and can't think.

Your task is to help him by telling him what to type.

Input
The first and only line of input contains an integer s (0 ≤ s ≤ 99), Tavas's score.

Output
In the first and only line of output, print a single string consisting only from English lowercase letters and hyphens ('-'). Do not use spaces.

Input:
6

Output:
six
"""
ones = [
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen"
]

tens = [
    "", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"
]

number = int(input())
if(number < 20):
    print(ones[number])
else:
    ten_digit = number // 10
    one_digit = number % 10
    if(one_digit == 0):
        print(tens[ten_digit])
    else:
        print(tens[ten_digit] + "-" + ones[one_digit])