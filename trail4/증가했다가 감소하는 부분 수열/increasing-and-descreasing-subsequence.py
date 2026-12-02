n = int(input())
sequence = list(map(int, input().split()))

# Please write your code here.

# N개의 정수가 주어졌을 떄, 가장 긴 증가-감소 부분 수열의 길이


## dp 배열 정의
inc = [1] * n
dec = [1] * n


for i in range(n):
    for j in range(i):
        if sequence[i] > sequence[j]:
            inc[i] = max(inc[i], inc[j]+1)
        elif sequence[i] < sequence[j]:
            dec[i] = max(dec[i], inc[j]+1, dec[j]+1)

answer = max(max(inc), max(dec))
print(answer)

