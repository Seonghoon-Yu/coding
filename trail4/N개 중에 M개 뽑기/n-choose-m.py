N, M = map(int, input().split())

# Please write your code here.


# n 자리 이진 수 중 1의 개수가 정확히 m개

# 1 이상 N이하의 정수 중 M개의 정수를 골라 만들 수 있는 모든 조합.


def dfs(index, total):
    if len(total) == M:
        print(*total)
        return

    for i in range(index,N+1):
        total.append(i)
        dfs(i+1, total)
        total.pop()
    

dfs(1,[])