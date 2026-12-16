n, m = map(int, input().split())
quests = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.

'''
N개의 퀘스트 정보가 주어졌을 때 수행할 퀘스트를 잘 골라 각 퀘스트로부터 얻은 경험치의 총합이 M 이상이며 걸리는 총 시간이 최소
'''
######### dp가 m보다 커야함.
####### m보다 상한을 어떻게? max 값 더하기
max_exp = 0
for exp, time in quests:
    max_exp = max(max_exp, exp)


INF = float('inf')
dp = [INF] * (m+max_exp+1) ## 경험치
dp[0] = 0

for exp, time in quests:
    for i in range(m+max_exp, exp-1, -1):
        if dp[i-exp] == INF:
            continue
        
        dp[i] = min(dp[i], dp[i-exp]+time)

print(min(dp[m:]) if min(dp[m:]) != INF else -1)
