n = int(input())
jobs = [tuple(map(int, input().split())) for _ in range(n)]
s = [job[0] for job in jobs]
e = [job[1] for job in jobs]
p = [job[2] for job in jobs]

# Please write your code here.

# N개 알바 정보
# 적절히 알바 선택하여 겹치지 않게 얻을 수 있는 돈 최대.

## dp에 돈으로 기록
dp = [0] * n
for i in range(n):
    dp[i] = p[i]

for i in range(n):
    for j in range(n):
        if e[j] < s[i]:
            dp[i] = max(dp[i], dp[j]+p[i])

print(max(dp))
# print(dp)