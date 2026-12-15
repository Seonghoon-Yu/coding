n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.


### N개의 정수가 주어졌을 떄 이를 정확히 2개


total = sum(arr)

dp = [-1] * (total+1)
dp[0] = 0

######## index를 차이로 풀어보기

for num in arr:
    new_dp = [-1] * (total+1)
    for d in range(total+1):
        if dp[d] == -1:
            continue
        
        big = dp[d]
        small = dp[d] - d

        ## 큰거에 넣음
        new_big = dp[d] + num
        new_d = d + num
        
        # dp[new_d] = max(new_big, dp[new_d])
        
        new_dp[new_d] = max(new_big, new_dp[new_d])

        ## 작은거에 넣음
        new_small = small + num
        new_d = abs(big - new_small)
        new_big = max(new_small, big)
        
        # dp[new_d] = max(new_big, dp[new_d])
        new_dp[new_d] = max(new_big, new_dp[new_d])

    dp = new_dp

if dp[0] == -1:
    print('No')
else:
    print('Yes')


# for num in arr:
#     for i in range(total, num-1, -1):
#         if dp[i-num] != -1:
#             dp[i] = True


# # print(dp)
# # print(dp[(total)//2])
# # print(len(dp))
# # print(total)
# # print(total//2)

# if dp[(total)//2] != -1 and total % 2 == 0:
#     print('Yes')
# else:
#     print('No')