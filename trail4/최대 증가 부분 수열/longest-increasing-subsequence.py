n = int(input())
m = list(map(int, input().split()))

# Please write your code here.
# N개의 정수가 주어졌을 때, 가장 긴 증가 부분 수열의 길이
# 원소들이 계속 증가.
# 수열은 순서대로 나열.


## 어떤 값을 저장해야 하지?
## 

## 배열 정의
dp = [1] * n

## 점화식
'''
if dp[j] < dp[i]
    dp[i] = max(dp[j], dp[i]) +1

'''


for i in range(n):
    ## 현재 숫자가 마지막 이라면?
    for j in range(i):
        # 현재 숫자 이전 값들 확인
        if m[i] > m[j]:
            dp[i] = max(dp[i], dp[j]+1)

answer = 0
for d in dp:
    answer = max(d,answer)

print(answer)