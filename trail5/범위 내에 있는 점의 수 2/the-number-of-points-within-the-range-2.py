import sys

input = sys.stdin.readline

n, q = map(int, input().split())
points = list(map(int, input().split()))
ranges = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.
'''
수평선 위의 서로 다른 위치에 N개의 점이 놓여있다.
주어진 Q개의 범위 각각에 점이 몇 개 씩 있는지 구하는 프로그램
'''

'''
prefix를 어떻게 정의할 것인가 ..
1 2 3 4 5 6 7 좌표별로 prefix 하고, - 선 길이만큼 - 해줌
'''

points.sort()

max_len = 0
for x, y in ranges:
    max_len = max(y, max_len)
max_len = max(max_len, n)
for p in points:
    max_len = max(max_len, p)
prefix = [0] * (max_len+1)
arr = [0] * (max_len+1)

for p in points:
    arr[p] = 1

# print(arr)
for i in range(max_len+1):
    prefix[i] = prefix[i-1] + arr[i]

answer = []
for x, y in ranges:
    if x == 0:
        total = prefix[y]
    else:
        total = prefix[y] - prefix[x-1]
    answer.append(total)

# print(prefix)
# print(arr)
# print(answer)
for a in answer:
    print(a)