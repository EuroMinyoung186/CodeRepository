N, K = map(int, input().split())
queue = []
visited = [False for _ in range(300001)]
answer = 100000

if N > K:
    print(N - K)
else:
    queue.append((K, 0))
    visited[K] = True
    while queue:
        num, cnt = queue.pop(0)
       
        tmp = num
        if num == N:
            print(cnt)
            break
        if num < 0:
            continue
        while tmp % 2 == 0 and tmp != 0:
            if not visited[tmp//2]:
                queue.append((tmp//2, cnt))
                visited[tmp // 2] = True
            tmp = tmp // 2
        if not visited[num-1]:
            queue.append((num-1, cnt+1))
            visited[num-1] = True
        if not visited[num+1]:
            queue.append((num+1, cnt+1))
            visited[num+1] = True

    