import math

answer = 0
def solution(numbers):
    
    max_num = 10000000
    primes = [1 for _ in range(max_num+1)]
    primes[1] = 0
    primes[0] = 0
    visited = [1 for _ in range(max_num+1)]
    
    def prime_collect():        
        for i in range(2, int(math.sqrt(max_num))+1):
            if primes[i] == 1:
                for j in range(i*2, max_num, i):
                    primes[j] = 0
        
    def combine(remain_numbers, current_number = 0):
        global answer
        
        for remain_number in remain_numbers:
            next_number = current_number * 10 + remain_number
            if primes[next_number] and visited[next_number]:
                print(next_number)
                answer+=1
                visited[next_number] = 0
                
            next_remain_numbers = remain_numbers.copy()
            next_remain_numbers.remove(remain_number)

            combine(next_remain_numbers, next_number)
            
    numbers = list(map(int, list(numbers)))
    prime_collect()
    combine(numbers)
    return answer

    