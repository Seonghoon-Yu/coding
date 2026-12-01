n, m = map(int, input().split())
A = list(map(int, input().split()))

# Please write your code here.



answer = 0
def dfs(index, total):
    global answer
    if len(total) == m:
        # print(total)
        result = 0
        for t in total:
            result ^= t
        
        answer = max(answer, result)
        return


    for i in range(index, len(A)):
        total.append(A[i])
        dfs(i+1, total)
        total.pop()

dfs(0,[])


print(answer)