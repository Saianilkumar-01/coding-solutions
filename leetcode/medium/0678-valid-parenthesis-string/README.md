# Valid Parenthesis String

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s` containing only three types of characters: `'('`, `')'` and `' *'`, return `true`* if *`s`* is **valid** *.

The following rules define a **valid** string:

- Any left parenthesis `'('` must have a corresponding right parenthesis `')'`.
- Any right parenthesis `')'` must have a corresponding left parenthesis `'('`.
- Left parenthesis `'('` must go before the corresponding right parenthesis `')'`.
- `'*'` could be treated as a single right parenthesis `')'` or a single left parenthesis `'('` or an empty string `""`.

 

Original
Python3
 **Example 1:** 

```
Input: s = "()"
Output: true

```

 **Example 2:** 

```
Input: s = "(*)"
Output: true

```

 **Example 3:** 

```
Input: s = "(*))"
Output: true

```

 **Example 4:** 

```
Input: s = "("
Output: false

```

 

 **Constraints:** 

- `1 <= s.length <= 100`
- `s[i]` is `'('`, `')'` or `'*'`.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 32.71%)  
**Submitted:** 2026-12-29T06:30:31.313Z  

```py
class Solution:
    def checkValidString(self, s: str) -> bool:

        star_stack = []
        para_stack = []

        for i , ch in enumerate(s):

            if ch == "(":
                para_stack.append(i)
            elif ch == "*":
                star_stack.append(i)
            else:

                if para_stack:
                    para_stack.pop()
                elif star_stack:
                    star_stack.pop()
                else:
                    return False

        while para_stack and star_stack:

            if para_stack[-1] > star_stack[-1]:
                return False
            
            para_stack.pop()
            star_stack.pop()
        return not para_stack
        
```

---

[View on LeetCode](https://leetcode.com/problems/valid-parenthesis-string/)