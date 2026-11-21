N, K = map(int, input().split())

arrN = []
arrK = []
dp = [0, 1]

N = N - 1
while N:
    arrN.append(N%2)
    N = N//2
arrN = arrN[::-1]
    
while K:
    arrK.append(K%2)
    K = K//2
arrK = arrK[::-1]

for i in range(2, len(arrK) + 1):
    dp.append(0)
    for j in range(1, i):
        dp[i] += dp[i-j] + (j-1)*(2**(i-j-1))
    dp[i] = dp[i] + 1

cnt = 0 
cntN, cntK = 0,0
for i in range(len(arrN)):
    if arrN[i] == 1:
        cntN += dp[len(arrN) - i] + cnt * (2**(len(arrN) - i - 1))
        cnt += 1

cnt = 0
for i in range(len(arrK)):
    if arrK[i] == 1:
        cntK += dp[len(arrK) - i] + cnt * (2**(len(arrK) - i - 1))
        cnt += 1


print(cntK - cntN)
        
    
    
    






