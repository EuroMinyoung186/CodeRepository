N, K = map(int, input().split())
queue = []
visited = [False for _ in range(300001)]
answer = 100000

if N > K:
    print(N - K)
    for i in range(N, K-1, -1):
        print(i, end = ' ')
else:
    queue.append((K, [K]))
    visited[K] = True
    while queue:
        num, lst = queue.pop(0)
    
        if num == N:
            print(len(lst) - 1)
            for t in reversed(lst):
                print(t, end=' ')
            break
        if num < 0:
            continue
        if num%2==0 and not visited[num//2]:
            queue.append((num//2, lst + [num//2]))
            visited[num // 2] = True
        if not visited[num-1]:
            queue.append((num-1, lst + [num - 1]))
            visited[num-1] = True
        if not visited[num+1]:
            queue.append((num+1, lst + [num + 1]))
            visited[num+1] = True

    