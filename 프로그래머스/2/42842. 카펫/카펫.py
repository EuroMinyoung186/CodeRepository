import math

def solution(brown, yellow):
    answer = []
    total = brown + yellow
    for x in range(3, int(math.sqrt(total)) + 1):
        if total % x == 0:
            y = total // x
            total_brown = 2 * y + 2 * x - 4
            if total_brown == brown:
                return [y, x]
            
            
        
    
    return answer