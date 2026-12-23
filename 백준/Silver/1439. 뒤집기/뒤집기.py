s = input()

flag = int(s[0])
cnt = [0, 0]
cnt[flag] = 1
for c in s[1:]:
    c = int(c)
    if flag != c:
        
        flag = 1 - flag
        cnt[flag] += 1
        
print(min(cnt[0], cnt[1]))
        