n, m = map(int, input().split())
w, v = zip(*[tuple(map(int, input().split())) for _ in range(n)])
weights, values = list(w), list(v)

# Please write your code here.

## 합이 M을 넘지 않도록 하면서 가치의 합은 최대.


dp = [-1] * (m+1)
dp[0] = 0


for j, w in enumerate(weights):
    for i in range(m, w-1, -1):
        dp[i] = max(dp[i-w]+values[j], dp[i])

# if dp[m] != -1:
print(max(dp))
# else:
#     print(max(dp))