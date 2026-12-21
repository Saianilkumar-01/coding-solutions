MOD = 10**9 + 7
# cook your dish here
t = int(input())
for _ in range(t):
    
    n , k = map(int,input().split())
    s = input().strip()
    
    
    count = 0
    ans =1
    prev = -1
    
    for i in range(n):
        if s[i] in "aeiou":
            count += 1
            
            if count > k and (count - 1) % k == 0:
                ans = (ans * ( i - prev)) % MOD
                
            prev = i
                
    print(ans)