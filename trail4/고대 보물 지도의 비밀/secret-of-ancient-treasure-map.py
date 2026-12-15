n, k = map(int, input().split())
nums = list(map(int, input().split()))

# Please write your code here.


## 양은 보물에 가까움
## 음은 멀어짐
## 연속된 음수 K개 초과하면 위험.
## 음수가 K개 이하로 나오는 연속 합 중 최댓값

## 2단 DP

## DP에는 i는 현재 수 j는 음수 수.

INF = float('inf')
dp = [[-INF] * (k+1) for _ in range(n+1)]
dp[0][0] = 0

for i in range(n):
    if nums[i] >= 0:
        dp[i+1][0] = nums[i]
    
    elif k >= 1:
        dp[i+1][1] = nums[i]


    for j in range(k+1):
        '''
        점화식
        if nums 가 양수
        dp[i][j] = max(dp[i-1][j] + nums[i], dp[i][j] 
        '''
        if dp[i][j] == -INF:
            continue

        if nums[i] >= 0:
            dp[i+1][j] = max(dp[i][j] + nums[i], dp[i+1][j])
        elif j < k:
            dp[i+1][j+1] = max(dp[i][j] + nums[i], dp[i+1][j+1])

        # if nums[i] < 0:
        #     dp[i]

answer = -INF
for i in range(1, n+1):
    answer = max(max(dp[i]), answer)
print(answer)