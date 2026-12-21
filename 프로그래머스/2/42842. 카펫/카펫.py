import math

def solution(brown, yellow):
    answer = []
    
    return [int(0.5 * ((brown+4)/2 + math.sqrt(((brown-4)/2)**2 - 4 * yellow))), int(0.5 * ((brown+4)/2 - math.sqrt(((brown-4)/2)**2 - 4 * yellow)))]
    