n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

### DP 배열 정의
dp = [-1] * n
dp[0] = 0

## 점화식
for i in range(n):
    for j in range(i):
        if dp[j] != -1:
            if i-j <= arr[j]:
                dp[i] = max(dp[i], dp[j]+1)

# print(dp)
print(max(dp))