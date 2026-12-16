n, m = map(int, input().split())
A = list(map(int, input().split()))

# Please write your code here.
## N개의 원소로 이루어진 수열 A
## 수열 A의 부분 수열 내 원소의 합이 M이 되는 경우 중 가능한 최소 수열의 길이

INF = float('inf')
dp = [INF] * (m+1)
dp[0] = 0

for a in A:
    for i in range(m, -1, -1):
        if i >= a:
            dp[i] = min(dp[i], dp[i-a]+1)

print(dp[m] if dp[m] != INF else -1)
