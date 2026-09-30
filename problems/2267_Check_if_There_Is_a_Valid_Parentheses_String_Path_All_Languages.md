# Maximum Nesting Depth After Split

## Problem

Given a valid parentheses string `seq`, split its characters into two subsequences `A` and `B` such that:

* `A` is a valid parentheses string.
* `B` is a valid parentheses string.
* Every character belongs to exactly one of `A` or `B`.
* The maximum of `depth(A)` and `depth(B)` is minimized.

Return an array where:

* `0` means the character belongs to `A`.
* `1` means the character belongs to `B`.

The subsequences do not need to be contiguous.

---

## Approach

The key idea is to divide the parentheses based on their **nesting depth**.

While traversing the string, maintain the current nesting depth.

### For `(`

When we encounter an opening parenthesis:

```text
depth += 1
```

The parenthesis is now at the new depth.

We assign it to:

```text
depth % 2
```

So:

* Odd depth → group `1`
* Even depth → group `0`

### For `)`

For a closing parenthesis, it belongs to the current nesting level **before leaving that level**.

Therefore:

```text
answer = depth % 2
depth -= 1
```

This ensures that matching opening and closing parentheses are assigned to the same group.

---

## Why Does This Work?

Suppose the original string has nested parentheses:

```text
((()))
```

The nesting depths are:

```text
(  → depth 1
(  → depth 2
(  → depth 3
)  → depth 3
)  → depth 2
)  → depth 1
```

Assigning based on depth parity gives:

```text
Depth:  1 2 3 3 2 1
Group:  1 0 1 1 0 1
```

So the two groups contain alternating nesting levels.

Instead of one group containing all the nesting:

```text
1 → 2 → 3
```

the nesting is distributed:

```text
Group 0 → depth 2
Group 1 → depths 1, 3
```

Therefore, the maximum depth of either subsequence is reduced.

---

## Important Observation

If the original maximum depth is `D`, splitting the nesting levels between two groups means the minimum possible maximum depth is:

```text
ceil(D / 2)
```

Assigning based on:

```text
depth % 2
```

achieves this minimum.

---

## Example

### Input

```text
seq = "(()())"
```

Track the depth:

```text
Character:  (  (  )  (  )  )
Depth:      1  2  2  2  2  1
Group:      1  0  0  0  0  1
```

Output:

```text
[1, 0, 0, 0, 0, 1]
```

This is a valid answer.

The problem allows multiple valid optimal answers, so it does not have to match the sample output exactly.

---

## Algorithm

1. Initialize `depth = 0`.
2. Traverse every character in `seq`.
3. If the character is `(`:

   * Increase `depth`.
   * Assign `depth % 2` to the answer.
4. If the character is `)`:

   * Assign `depth % 2` to the answer.
   * Decrease `depth`.
5. Return the answer.

---

## Code

```python
class Solution:
    def maxDepthAfterSplit(self, seq: str):
        ans = []
        depth = 0

        for ch in seq:
            if ch == '(':
                depth += 1

            ans.append(depth % 2)

            if ch == ')':
                depth -= 1

        return ans
```

---

## Complexity

Let `n` be the length of `seq`.

### Time Complexity

```text
O(n)
```

We visit every character exactly once.

### Space Complexity

```text
O(n)
```

The answer array contains one value for every character.

The additional variable `depth` requires only:

```text
O(1)
```

extra space.

---

## Core Pattern to Remember

The main trick is:

```text
Current nesting depth → odd/even → group
```

In short:

```text
group = depth % 2
```

This distributes alternating nesting levels between the two subsequences and minimizes the maximum nesting depth.
