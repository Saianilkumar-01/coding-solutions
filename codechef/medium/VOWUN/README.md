# VOWUN

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Vowel Partition

You are given a string $S$ of length $N$, consisting of lowercase English letters, and an integer $K$.

Divide $S$ into **one or more non-empty contiguous substrings** such that **each substring contains exactly $K$ vowels**. Every character of $S$ must belong to **exactly one** substring, and the **original order** of the characters must be preserved.

Two partitions are considered **different** if they differ in **at least one cut position**. A partition with **no cuts** (the whole string as one substring) is also a valid partition if it satisfies the rule.

Find the **total number of valid partitions**. Since the answer can be large, print it **modulo $10^9 + 7$**.

The vowels are **`a`, `e`, `i`, `o` and `u`**.

### Input Format
- The first line contains an integer $T$: the number of test cases.
- Each test case consists of two lines:
- The first line contains two space-separated integers $N$ and $K$: the length of the string and the required number of vowels in each substring.
- The second line contains the string $S$.
### Output Format

For each test case, print on a **separate line** the number of valid partitions **modulo $10^9 + 7$**.

### Constraints
- $1 \le T \le 10^{4}$
- $1 \le N \le 10^{6}$
- $1 \le K \le N$
- $|S| = N$
- $S$ consists only of lowercase English letters.
- $S$ contains **at least one vowel**, and the **total number of vowels is divisible by $K$**.
- The sum of $N$ over all test cases does not exceed $10^{6}$.
### Sample 1:
Input
Output
```
5
5 1
apple
6 2
aebcio
5 2
hello
7 1
abecidu
5 1
bbabb
```
```
4
3
1
8
1
```
### Explanation:
- **Test case 1:** `apple` has two vowels, `a` and `e`. The four ways to give each substring exactly one vowel are `a | pple`, `ap | ple`, `app | le` and `appl | e`. The answer is **$4$**.
- **Test case 2:** `aebcio` has four vowels. The three ways to give each substring exactly two vowels are `ae | bcio`, `aeb | cio` and `aebc | io`. The answer is **$3$**.
- **Test case 3:** `hello` has exactly two vowels, `e` and `o`, so the only valid partition is the whole string. The answer is **$1$**.

## Solution

**Language:** Python  
**Runtime:** 0.28 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T13:40:06.997Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/VOWUN)