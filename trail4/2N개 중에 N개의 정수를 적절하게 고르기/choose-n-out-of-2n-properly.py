n = int(input())
num = list(map(int, input().split()))

# Please write your code here.

#### 2N개의 정수로 이루어진 수열 A
# 주어진 수를 각각 두그룹으로 나눠서 그훕 원소합의 차가 최소.

## 주어진 seq에서 N개를 고르는 조합 문제.

answer = float('inf')
def dfs(index, total):
    global answer

    if len(total) == n:
        
        total_sum = sum(num)
        selected_sum = sum(total)
        remain_sum = total_sum - selected_sum
        result_sum = abs(selected_sum - remain_sum)

        answer = min(answer, result_sum)    

        return

    
    for i in range(index, 2*n):
        total.append(num[i])
        dfs(i+1,total)
        total.pop()
    

dfs(0,[])

print(answer)