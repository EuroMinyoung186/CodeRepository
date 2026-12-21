def solution(n):
    answer = [[]]
    def recursive(n, s, e):
        if n == 1:
            return [[s, e]]
        return recursive(n-1, s, 6 - s - e) + [[s, e]] + recursive(n-1, 6 - s - e, e)
    print(recursive(3, 1, 3))
    answer = recursive(n, 1, 3)
    return answer