n = int(input())

# Please write your code here.

## 정수 N을 1, 2, 5의 합으로 나타내는 방법의 수를 구하는 프로그램.
## 더하는 순서가 다르면 다른 조합.

nums = [1, 2, 5]

min_INF = -float('inf')
dp = [0] * (n+1)
dp[0] = 1

for i in range(1, n+1):
    for num in nums:
        if i >= num:
            dp[i] += dp[i-num]

# print(dp)
print(dp[n] % 10007)
