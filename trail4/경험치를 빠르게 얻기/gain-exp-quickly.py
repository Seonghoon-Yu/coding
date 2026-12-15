n, m = map(int, input().split())
quests = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.


############### 경험치가 M
## N개의 퀘스트 정보, 수행할 퀘스트를 잘 골라, 각 퀘스트로부터 얻은 경험치 총합이 M 이상이며 걸리는 총 시간이 최소.

INF = float('inf')
total = sum([exp for (exp, time) in quests])
dp = [INF] * (total+1) ## time
dp[0] = 0

# print(quests)

for (exp, time) in quests:
    for i in range(total, exp-1, -1):
        dp[i] = min(dp[i], dp[i-exp] + time)

# print(dp)
answer = INF
for i in range(m, total+1):
    answer = min(answer, dp[i])

if answer == INF:
    print(-1)
else:
    print(answer)