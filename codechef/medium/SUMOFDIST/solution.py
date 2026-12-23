# cook your dish here


t = int(input())

for _ in range(t):
    
    a,b,d = map(int,input().split())
    
    dist = abs(a-b)
    
    if d < dist or (d - dist) % 2:
        print(0)
    elif d == dist:
        print(dist + 1)
    else:
        print(2)