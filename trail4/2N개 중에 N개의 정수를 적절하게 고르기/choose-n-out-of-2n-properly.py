n = int(input())
num = list(map(int, input().split()))

# Please write your code here.

min_sum = float('inf')
def dfs(index, total):
    global min_sum
    if len(total) == n:
        cur_sum = sum(total)
        total_sum = sum(num)
        remain_sum = total_sum - cur_sum
        min_sum = min(abs(cur_sum-remain_sum), min_sum)

        return

    for i in range(index, 2*n):
        total.append(num[i])
        dfs(i+1, total)
        total.pop()

dfs(0, [])
print(min_sum)