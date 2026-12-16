n, m = map(int, input().split())
w, v = zip(*[tuple(map(int, input().split())) for _ in range(n)])
weights, values = list(w), list(v)

# Please write your code here.

'''
N개의 보석 정보
각 보석을 최대 한번씩만 선택하여 무게의 합이 M을 넘지 않고 가치의 합은 최대
'''

INF = float('inf')
dp = [-INF] * (m+1)
dp[0] = 0

for j, weight in enumerate(weights):
    for i in range(m, weight-1, -1):
        if dp[i-weight] != -INF:
            dp[i] = max(dp[i-weight] + values[j], dp[i])

print(max(dp))