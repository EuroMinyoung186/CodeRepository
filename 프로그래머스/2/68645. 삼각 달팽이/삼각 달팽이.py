def solution(n):
    answer = []
    visited = [[0 for _ in range(i)] for i in range(1, n+1)]
    flag = 'down'
    
    total = n * (n+1) // 2
    y, x = 0, 0
    num = 1
    
    while True:
        visited[y][x] = num
        if num == total:
            break
        
        if flag == 'down':
            if y+1 < n and visited[y+1][x] == 0:
                y += 1
                
            else:
                flag = 'right'
                if x < y and visited[y][x+1] == 0:
                    x+=1
                          
        elif flag == 'right':
            if x < y and visited[y][x+1] == 0:
                x += 1
            else:
                flag = 'up'
                if y-1 >= 0 and x-1 >= 0 and visited[y-1][x-1] == 0:
                    y -= 1
                    x -= 1
        
        else:
            if y-1 >= 0 and x-1 >= 0 and visited[y-1][x-1] == 0:
                y -= 1
                x -= 1
            else:
                flag = 'down'
                if y+1 < n and visited[y+1][x] == 0:
                    y += 1
        
                
        
        
        
        num+=1
            
    answer = [v for visit in visited for v in visit]  
    return answer