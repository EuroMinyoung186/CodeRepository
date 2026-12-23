Y, X = map(int, input().split())

visited = [[0 for _ in range(X)] for _ in range(Y)]
wall = []
queue = []
dy = [0, 0, 1, -1]
dx = [1, -1, 0, 0]
cnt = 0
max_cnt = 0

for y in range(Y):
    num = list(map(int, input().split()))
    wall.append(num)
    
for y in range(Y):
    for x in range(X):
        if visited[y][x] == 0 and wall[y][x]:
            queue.append((y, x))
            visited[y][x] = 1
            cnt += 1
            current_count = 1
            while len(queue):
                tmp_y, tmp_x = queue.pop(0)
                for i in range(len(dy)):
                    ny, nx = tmp_y + dy[i], tmp_x + dx[i]
                    if 0 <= ny < Y and 0 <= nx < X and visited[ny][nx] == 0 and wall[ny][nx] == 1:
                        queue.append((ny, nx))
                        visited[ny][nx] = 1
                        current_count += 1

            max_cnt = max(current_count, max_cnt)
                        
print(cnt)     
print(max_cnt)