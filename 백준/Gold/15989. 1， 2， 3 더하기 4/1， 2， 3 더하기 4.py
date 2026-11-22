import sys

input = sys.stdin.readline

N = int(input())
dp = [[0,0,0,0] for _ in range(10001)]

dp[1][1] = 1
dp[2][1] = 1
dp[2][2] = 1
dp[3][1] = 1
dp[3][2] = 1
dp[3][3] = 1

for j in range(4, 10001):
    dp[j][1] = dp[j-1][1] 
    dp[j][2] = dp[j-2][2] + dp[j-2][1]
    dp[j][3] = dp[j-3][3] + dp[j-3][2] + dp[j-3][1]

for i in range(N):       
    M = int(input())
    print(dp[M][1] + dp[M][2] + dp[M][3])
    