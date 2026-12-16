n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

prefix = [0] * (n+1)

for i in range(1, n+1):
    prefix[i] = prefix[i-1] + arr[i-1]

answer = 0
for i in range(1, n+1):
    for j in range(i):
        total = prefix[i] - prefix[j]
        if total == k:
            answer += 1

print(answer)