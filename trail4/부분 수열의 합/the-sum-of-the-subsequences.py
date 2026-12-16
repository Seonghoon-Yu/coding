n, m = map(int, input().split())
nums = list(map(int, input().split()))

# Please write your code here.


'''
N개의 원소로 이루어진 수열 A, 수열 A의 부분 수열 내 원소의 합이 M이 되는 경우가 있는지 판단.
부분 수열이란 수열에서 순서대로 원소를 골랐을 떄 나올 수 있는 경우의 수.
'''

dp = [0] * (m+1)
dp[0] = 1

for num in nums:
    for i in range(m, num-1, -1):
        if dp[i-num] != 0:
            dp[i] = 1


print('Yes' if dp[m] != 0 else 'No')