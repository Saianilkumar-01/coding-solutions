# cook your dish here

t = int(input())

for _ in range(t):
    
    n = int(input())
    
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    
    a.sort()
    b.sort()
    
    mid = n // 2
    ans = float('inf')
    
    for i in range(mid,n):
        j = n + mid - 1-i
        ans =min(ans,a[i]+b[j])
        
        
    print(ans)