# F1 Score

Advanced | problemset | classical-ml | metrics

Compute the F1 score, the harmonic mean of precision and recall.

Implement `solve(precision, recall)`.

**Returns.** Return a float in $[0,1]$. If precision and recall are both $0$ return `0.0`.

### Examples

**Example 1**

Input:

```python
solve(0.5, 0.5)
```

Output:

```text
0.5
```

**Example 2**

Input:

```python
solve(1.0, 0.25)
```

Output:

```text
0.4
```

**Example 3**

Input:

```python
solve(0.0, 0.0)
```

Output:

```text
0.0
```
