import sys

input = sys.stdin.readline

N, M = map(int, input().split())
miro = []
q = []
visited = [[False for _ in range(M)] for _ in range(N)]
answer = 0

dx = [-1, 0, 1, 0]
dy = [0, -1, 0, 1]
    
for i in range(N):
    row = input()
    miro.append(list(row))

for i in range(N):
    for j in range(M):
        if miro[i][j] == 'F':
            q.append((i, j, 'F', 0))

for i in range(N):
    for j in range(M):
        if miro[i][j] == 'J':
            q.append((i, j, 'J', 0))
            visited[i][j] = True
    
    
while q:
    n,m,tgt,t = q.pop(0)
    if tgt == 'F':
        for i in range(len(dx)):
            if 0 <= n + dy[i] < N and 0 <= m + dx[i] < M and (miro[n+dy[i]][m+dx[i]] == '.' or miro[n+dy[i]][m+dx[i]] == 'J'):
                q.append((n+dy[i], m+dx[i], 'F', t+1))
                miro[n+dy[i]][m+dx[i]] = 'F'
    else:
        for i in range(len(dx)):
            if n+dy[i] < 0 or n+dy[i] >= N or m+dx[i] < 0 or m+dx[i] >= M:
                answer = t+1
                q = []
                break
                
            if 0 <= n+dy[i] < N and 0 <= m+dx[i] < M and (not visited[n+dy[i]][m+dx[i]]) and miro[n+dy[i]][m+dx[i]] == '.':
                q.append((n+dy[i], m+dx[i], 'J', t+1))
                visited[n+dy[i]][m+dx[i]] = True
                
print(answer if answer else "IMPOSSIBLE")
            
    