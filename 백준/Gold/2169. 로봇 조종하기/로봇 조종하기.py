import sys

input = sys.stdin.readline

N, M = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(N)]

dp = [0] * M

dp[0] = arr[0][0]
for j in range(1, M):
    dp[j] = dp[j-1] + arr[0][j]

for i in range(1, N):
    left = [0] * M
    right = [0] * M

    left[0] = dp[0] + arr[i][0]
    for j in range(1, M):
        left[j] = max(left[j-1], dp[j]) + arr[i][j]

    right[M-1] = dp[M-1] + arr[i][M-1]
    for j in range(M-2, -1, -1):
        right[j] = max(right[j+1], dp[j]) + arr[i][j]

    for j in range(M):
        dp[j] = max(left[j], right[j])

print(dp[M-1])