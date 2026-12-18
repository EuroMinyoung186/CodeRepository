def solution(places):
    answer = []
    test1 = [[-1, 0], [1, 0], [0, -1], [0,1]]
    test2 = [[-1, -1], [1,1], [-1, 1], [1, -1]]
    test3 =  [[2,0], [0,2], [-2,0], [0, -2]]
    for place in places:
        distance = True
        for i, p in enumerate(place):
            for j, ch in enumerate(p):
                if ch == 'P':
                    for y, x in test1:
                        if 0 <= i+y < 5 and 0 <= j+x < 5 and place[i+y][j+x] == 'P':
                            
                            distance = False
                    #test 2
                    for y, x in test2:
                        if 0 <= i+y < 5 and 0 <= j+x < 5:
                            if place[i+y][j+x] == 'P':
                                if place[i][j+x]!='X' or place[i+y][j]!='X':
                                    distance = False

                    #test 3
                    for y, x in test3:
                        if 0 <= i+y < 5 and 0 <= j+x < 5 and place[i+y][j+x] == 'P':
                            if place[i+y//2][j+x//2] != 'X':
                                distance = False
                            
        answer.append(1 if distance else 0)
    
    
    
        
    
    
    
    return answer