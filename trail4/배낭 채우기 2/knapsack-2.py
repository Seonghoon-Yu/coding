n, m = map(int, input().split())
w, v = zip(*[tuple(map(int, input().split())) for _ in range(n)])
weights, values = list(w), list(v)

# Please write your code here.


## n개의 보석, M 무게 넘지 않고, 가치합 ㅊ ㅚ대
## 0개 이상 원하는 만큼.


dp = [-1] * (m+1)
dp[0] = 0


for i in range(1, m+1):
    for j, w in enumerate(weights):
        if w <= i:
            dp[i] = max(dp[i-w]+values[j], dp[i])

print(max(dp))