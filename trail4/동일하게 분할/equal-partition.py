n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.


### N개의 정수가 주어졌을 떄 이를 정확히 2개


total = sum(arr)

dp = [-1] * (total+1)
dp[0] = 0


for num in arr:
    for i in range(total, num-1, -1):
        if dp[i-num] != -1:
            dp[i] = True


# print(dp)
# print(dp[(total)//2])
# print(len(dp))
# print(total)
# print(total//2)

if dp[(total)//2] != -1 and total % 2 == 0:
    print('Yes')
else:
    print('No')