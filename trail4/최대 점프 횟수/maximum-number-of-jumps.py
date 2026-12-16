n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.


'''
각 위치로부터 최대 점프 가능 거리 N
첫 번쨰 위치로부터 최대 몇번 점프
'''
INF = float('inf')
dp = [-INF] * n
dp[0] = 0

for i in range(n):
    for j in range(i):
        val = arr[j]
        if dp[j] != -INF:
            if val + j >= i:
                dp[i] = max(dp[i], dp[j]+1)

print(max(dp))