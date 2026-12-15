n = int(input())
jobs = [tuple(map(int, input().split())) for _ in range(n)]
s = [job[0] for job in jobs]
e = [job[1] for job in jobs]
p = [job[2] for job in jobs]

# Please write your code here.

'''
N개의 알바 정보,
적절하게 알바를 선택하여 일하는 기간이 겹치지 않게 하면서 얻을 수 있는 돈이 최대
동시에 2개이상 알바 불가능,
'''

lines = [(s1, e1, p1) for s1, e1, p1 in zip(s,e,p)]

## dp 배열 정의
dp = p[:]
# dp[0] = p[:]

for i in range(n):
    for j in range(i):
        if e[j] < s[i]:
            dp[i] = max(dp[j]+p[i], dp[i])
        # else:
        #     dp[i] = s[i]


print(max(dp))