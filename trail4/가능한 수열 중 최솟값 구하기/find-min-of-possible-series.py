n = int(input())

# Please write your code here.
## 가능한 수열 중 최솟값 구하기

## 길이가 N인 수열을 세 개의 숫자 4, 5, 6 으로만 구성.
## 길이가 N인 가능한 수열 중 앞에서부터 읽었을 때 사전순으로 가장 앞선 수열을 출력

def exist(seq):

    for i in range(len(seq)):
        for size in range(1, len(seq)//2+1):
            if seq[i:i+size] == seq[i+size:i+size+size]:
                return True

    return False ####### 중복수열이 없으면 False

import sys
def dfs(total):
    if len(total) == n:
        for t in total:
            print(t, end='')
        exit()


    for i in range(4, 7):
        total.append(i)
        if not exist(total):
            dfs(total)
        total.pop()

dfs([])
