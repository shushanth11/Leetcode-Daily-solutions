# 1784. Check if Binary String Has at Most One Segment of Ones

**Difficulty:** Easy

---

#  Problem

Given a binary string `s` without leading zeros, return **true** if the string contains **at most one contiguous segment of ones**.

---

# Example

| Input  | Output  | Explanation              |
| ------ | ------- | ------------------------ |
| `110`  | `True`  | Only one segment of `1`s |
| `1001` | `False` | Two segments of `1`s     |

---

#  Approach 1 — Iteration Logic

### Idea

Traverse the string and detect if the sequence of `1`s breaks more than once.

Example:

```
111000111
   ↑
segment break
```

If another `1` appears after a break → **invalid**.

### Code

```python
class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        n = len(s)
        segment_break = False

        for i in range(n - 1):
            if s[i] != s[i + 1]:
                if segment_break:
                    return False
                segment_break = True

        return True
```

### Complexity

| Metric           | Value    |
| ---------------- | -------- |
| Time Complexity  | **O(n)** |
| Space Complexity | **O(1)** |

---

# 🔵 Approach 2 — Pythonic Observation

### Key Insight

If multiple segments of `1`s exist, the pattern

```
01
```

must appear.

Example:

```
1110111
   ↑
01 indicates another segment starts
```

So we simply check:

```
"01" not in s
```

### Code

```python
class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        return "01" not in s
```

### Complexity

| Metric           | Value    |
| ---------------- | -------- |
| Time Complexity  | **O(n)** |
| Space Complexity | **O(1)** |

---

# ⚖️ Comparison

| Approach      | Pros                      | Cons                         |
| ------------- | ------------------------- | ---------------------------- |
| Iteration     | Clear algorithmic logic   | More code                    |
| Pattern Check | Very concise and pythonic | Requires pattern observation |

---

# ✅ Recommended Solution

The **pattern check approach** is the most elegant:

```python
return "01" not in s
```

---

⭐ **Learning:**
Sometimes problems can be solved using **pattern recognition instead of full iteration logic**.
