n = int(input())
sequence = list(map(int, input().split()))

# Please write your code here.

# N개의 정수가 주어졌을 떄, 가장 긴 증가-감소 부분 수열의 길이

## 부분 수열이란 수열의 원소들 중 임의로 몇 개를 골라 순서대로 나열한 수열.
# 원소들이 엄격하게 증가하다가 특정 순간부터는 엄격하게 감소하는 수열을 증가-감소 수열.

INF = float('inf')
## dp 배열 정의
inc = [1] * n
dec = [1] * n

## 초깃값
# inc[0] = sequence[0]
# dec[0] = sequence[0]


## 점화식


## 구현 (봉우리 잡고..)
for i in range(n):
    for j in range(i):
        if sequence[i] > sequence[j]:
            inc[i] = max(inc[i], inc[j]+1)

for i in range(n-1, -1, -1):
    for j in range(i+1, n):
        if sequence[i] > sequence[j]:
            dec[i] = max(dec[i], dec[j]+1)

answer = 0

for i in range(n):
    answer = max(inc[i] + dec[i] -1, answer)

print(answer)