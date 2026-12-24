# Elastic-Net Penalty

Intermediate | problemset | classical-ml | regularization

Compute the elastic-net penalty of a weight vector: an L1 term with strength `l1` plus an L2 term with strength `l2`, where the L2 term carries a factor $\tfrac12$.

Implement `solve(w,l1,l2)`.

**Returns.** Return a non-negative float $\;l_1\sum_j|w_j|+\tfrac12 l_2\sum_j w_j^2$.

### Examples

**Example 1**

Input:

```python
solve([1.0, -2.0], 0.1, 0.2)
```

Output:

```text
0.8
```

**Example 2**

Input:

```python
solve([0.0, 0.0, 0.0], 1.0, 1.0)
```

Output:

```text
0.0
```
