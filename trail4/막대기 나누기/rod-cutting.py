n = int(input())
profits = list(map(int, input().split()))
lengths = [i for i in range(1, len(profits)+1)]

# Please write your code here.


dp = [-1] * (n+1)
dp[0] = 0


for i in range(1, n+1):
    for j, l in enumerate(lengths):
        if l <= i:
            dp[i] = max(dp[i-l]+profits[j], dp[i])


print(dp[n])