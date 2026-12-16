import sys
input = sys.stdin.readline

n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

prefix = [0] * (n+1)
# prefix[0] = arr[0]

for i in range(n):
    prefix[i+1] = prefix[i] + arr[i]

answer = -float('inf')
for i in range(n-k+1):
    total = prefix[i+k] - prefix[i] 
    answer = max(answer, total)

print(answer)