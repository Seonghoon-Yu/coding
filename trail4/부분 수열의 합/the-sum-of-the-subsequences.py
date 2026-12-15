n, m = map(int, input().split())
A = list(map(int, input().split()))

# Please write your code here.
## N개의 원소로 이루어진 수열 A
# 수열 A의 부분 수열 내 원소의 합이 M이 되는 경우가 있는지 판단.

INF = float('inf')
dp = [INF] * (m+1)
dp[0] = 1
for a in A:
    for i in range(m, a-1, -1):
        # if a <= i:
        dp[i] = min(dp[i-a]+1, dp[i])

# print(dp)
if dp[m] != INF:
    print('Yes')
else:
    print('No')