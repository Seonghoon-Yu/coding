n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
## N개의 정수가 입력으로 주어지고, 연속한 부분 수열에 속한 원소들의 합이 최대

INF = float('inf')
dp = [-INF] * n
dp[0] = arr[0]

for i in range(1, n):
    
    
    dp[i] = max(
        dp[i-1] + arr[i],
        dp[i],
        arr[i] 
    )

print(max(dp))
