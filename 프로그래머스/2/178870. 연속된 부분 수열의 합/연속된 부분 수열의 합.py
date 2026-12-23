def solution(sequence, k):
    answer = [0, len(sequence)]
    sum_m = [0]
    for i in range(1, len(sequence)+1):
        sum_m.append(sum_m[i-1] + sequence[i-1])
    
    def find(tmp, target, start):
        end = len(tmp) - 1
        while start <= end:
            pivot = (start + end) // 2
            if tmp[pivot] == target:
                return pivot
            if tmp[pivot] < target:
                start = pivot + 1
            else:
                end = pivot - 1
        return -1
    
    for i in range(0, len(sequence)+1):
        end = find(sum_m, sum_m[i] + k, i)
        if end != -1:
            if answer[1] - answer[0] > end - i - 1:
                answer = [i, end - 1]
                
                
    return answer