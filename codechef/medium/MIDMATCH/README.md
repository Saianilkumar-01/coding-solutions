# MIDMATCH

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Max Median

A cooking contest has **$N$ chefs** and **$N$ ingredient boxes**, where $N$ is **odd**. Each chef must be given **exactly one box**, and **every box must go to exactly one chef**.

The $i$-th chef has a **skill** of $A_i$, and the $j$-th box has a **quality** of $B_j$. If the $i$-th chef gets the $j$-th box, the dish they cook scores **$A_i + B_j$** points.

Let the scores of the $N$ dishes be $C_1, C_2, \ldots, C_N$. The head judge only looks at the **median** of these scores. You decide which chef gets which box. Find the **maximum possible median** of $C$.

 **Note:** The median of an odd-sized list of integers is the **middle number when the list is sorted**. For example, the median of $[1]$ is $1$, the median of $[1, 5, 2]$ is $2$, and the median of $[30, 5, 5, 56, 3]$ is $5$.

### Input Format
- The first line contains a single integer $T$: the number of test cases.
- Each test case consists of three lines:
- The first line contains a single integer $N$.
- The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$: the skills of the chefs.
- The third line contains $N$ space-separated integers $B_1, B_2, \ldots, B_N$: the qualities of the boxes.
### Output Format

For each test case, print on a **separate line** the **maximum possible median** of the dish scores.

### Constraints
- $1 \le T \le 3 \cdot 10^{4}$
- $1 \le N < 3 \cdot 10^{5}$
- $N$ is **odd** 
- $1 \le A_i, B_i \le 10^{9}$
- The sum of $N$ over all test cases does not exceed $3 \cdot 10^{5}$.
### Sample 1:
Input
Output
```
3
1
10
25
3
1 6 6
2 2 7
5
10 4 93 5 16
4 34 62 6 26
```
```
35
8
50
```
### Explanation:
-

 **Test case 1:** There is one chef and one box, so the dish scores $10 + 25 = 35$, which is also the median.

-

 **Test case 2:** Give box $3$ to chef $1$, box $2$ to chef $2$ and box $1$ to chef $3$. The scores are $[1 + 7,\ 6 + 2,\ 6 + 2] = [8, 8, 8]$, with a median of $8$. It can be shown that this is the maximum possible median.

-

 **Test case 3:** One way of achieving a median of $50$ is:

- Chef $1$ gets box $3$, scoring $10 + 62 = 72$.
- Chef $2$ gets box $4$, scoring $4 + 6 = 10$.
- Chef $3$ gets box $5$, scoring $93 + 26 = 119$.
- Chef $4$ gets box $1$, scoring $5 + 4 = 9$.
- Chef $5$ gets box $2$, scoring $16 + 34 = 50$.

The scores are $[72, 10, 119, 9, 50]$, with a median of $50$. It can be shown that no other assignment gives a strictly larger median.

## Solution

**Language:** Python  
**Runtime:** 0.33 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T13:43:13.963Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/MIDMATCH)