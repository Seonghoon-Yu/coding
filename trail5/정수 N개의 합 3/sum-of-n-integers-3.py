n, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

'''
1 이상 100이하의 정수로 이루어진 NxN크기의 격자
격자 안에서 연속한 K개의 행과 K개의 열로 이루어진 KxK 크기의 정사각형을 하나 고를때 정사각형 안에 있는 정수들의 합의 최댓값
'''

'''
prefix를 어떻게 정의?
'''
prefix = [[0] * (n+1) for _ in range(n+1)]

for r in range(1, n+1):
    for c in range(1, n+1):
        prefix[r][c] = (prefix[r-1][c]
            + prefix[r][c-1]
            - prefix[r-1][c-1]
            + grid[r-1][c-1]
        )

answer = -float('inf')
for r in range(n+1-k):
    for c in range(n+1-k):
        total = (
            prefix[r][c]
            - prefix[r+k][c]
            - prefix[r][c+k]
            + prefix[r+k][c+k]
        )

        answer = max(total, answer)
# print(prefix)
print(answer)