n = int(input())
sequence = list(map(int, input().split()))

# Please write your code here.

# N개의 정수가 주어졌을 떄, 가장 긴 증가-감소 부분 수열의 길이


## dp 배열 정의

# 어디부터 감소하는지가 key ..?

dp = [[1] * 2 for _ in range(n)]
dp[0][0] = 1
dp[0][1] = 1

for i in range(n):
    for j in range(i):
        
        if sequence[i] > sequence[j]:
            dp[i][0] = max(dp[i][0], dp[j][0] + 1)
        if sequence[i] < sequence[j]:
            dp[i][1] = max(dp[i][1], dp[j][1] + 1)

        dp[i][1] = max(dp[i][0], dp[i][1])

answer = 0
for i in range(n):
    for j in range(2):
        c = dp[i][j]
        answer = max(answer, c)

print(answer)