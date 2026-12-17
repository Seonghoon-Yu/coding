n, k, b = map(int, input().split())
missing = [int(input()) for _ in range(b)]

# Please write your code here.

'''
N개 중 B개의 정수가 빠져 있음
빠진 B개중 일부를 다시 추가,
연속한 K개의 정수가 모두 존재하는 구간이 하나이상 생기도록
이떄 추가해야하는 정수 개수의 최솟값
'''

'''
prefix에 무엇을 담아야 하나
우선 하드 코딩?
'''

arr = [1] * (n+1)
arr[0] = 0
for m in missing:
    arr[m] = 0

prefix = [0] * (n+1)
for i in range(n+1):
    prefix[i] = arr[i] + prefix[i-1]

answer = 0
for i in range(n-k+1):
    total = prefix[i+k] - prefix[i]
    answer = max(total, answer)

# print(prefix)
# print(answer)
print(k-answer)