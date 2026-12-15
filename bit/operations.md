# Bitwise Operations

Bitwise operators perform calculations directly on the individual bits of integers.

## AND (`&`)

Returns `1` only where both operands contain `1`.

```text
  a = 20 = 0010100
  b = 45 = 0101101
            --------
  a & b =   0000100 = 4
```

## OR (`|`)

Returns `1` where either operand contains `1`.

```text
  a = 20 = 0010100
  b = 45 = 0101101
            --------
  a | b =   0111101
```

The result is:

```text
32 + 16 + 8 + 4 + 1 = 61
```

## XOR (`^`)

Returns `1` where exactly one operand contains `1`.

```text
  a = 20 = 0010100
  b = 45 = 0101101
            --------
  a ^ b =   0111001
```

The result is:

```text
32 + 16 + 8 + 1 = 57
```

## Left Shift (`<<`)

Shifts all bits to the left and adds zeros on the right.

```text
20 << 1 = 101000
20 << 2 = 1010000
20 << 3 = 10100000 = 160
```

A left shift by `b` places is equivalent to:

```python
20 << 3 == 20 * (2 ** 3)
20 << 3 == 20 * 8
20 << 3 == 160
```

## Right Shift (`>>`)

Shifts all bits to the right and discards the rightmost bits.

```text
20 >> 1 = 01010
20 >> 2 = 00101
20 >> 3 = 00010 = 2
```

A right shift by `b` places is equivalent to integer division:

```python
20 >> 3 == 20 // (2 ** 3)
20 >> 3 == 20 // 8
20 >> 3 == 2
```

## NOT (`~`)

Returns the bitwise complement of a number.

```text
  a  = 20 = 00010100
  ~a       = 11101011
```

Python uses two's complement, so:

```python
~a == -(a + 1)
~20 == -(20 + 1)
~20 == -21
```

## Operator Precedence and Associativity

Operators in the same row have the same precedence. Higher-precedence operators are evaluated first.

| Precedence | Operators | Description | Associativity |
|:--:|:--|:--|:--|
| 1 (Highest) | `(...)`, `[...]`, `{...}`, `(...)` call | Grouping, containers, and function calls | Left to right |
| 2 | `**` | Exponentiation | Right to left |
| 3 | `+x`, `-x`, `~x` | Unary positive, negative, and NOT | Right to left |
| 4 | `*`, `/`, `//`, `%`, `@` | Multiplication, division, and related operators | Left to right |
| 5 | `+`, `-` | Addition and subtraction | Left to right |
| 6 | `<<`, `>>` | Left and right shift | Left to right |
| 7 | `&` | Bitwise AND | Left to right |
| 8 | `^` | Bitwise XOR | Left to right |
| 9 | `\|` | Bitwise OR | Left to right |
| 10 | `<`, `<=`, `>`, `>=`, `==`, `!=`, `is`, `is not`, `in`, `not in` | Comparisons | Left to right |
| 11 | `not` | Boolean NOT | Right to left |
| 12 | `and` | Boolean AND | Left to right |
| 13 | `or` | Boolean OR | Left to right |
| 14 (Lowest) | `if ... else ...` | Conditional expression | Right to left |

For example, because `<<` has higher precedence than `&`, `20 << 1 & 45` is evaluated as `(20 << 1) & 45`.

## Quick Reference

| Operator | Name | Example | Result |
|:--|:--|:--|--:|
| `&` | AND | `20 & 45` | `4` |
| `\|` | OR | `20 \| 45` | `61` |
| `^` | XOR | `20 ^ 45` | `57` |
| `<<` | Left Shift | `20 << 3` | `160` |
| `>>` | Right Shift | `20 >> 3` | `2` |
| `~` | NOT | `~20` | `-21` |

## Bit Masking

Bit masking is a technique used to access or modify specific bits in an integer. The mask `1 << i` represents the bit at position `i`, where the rightmost bit is at position `0`.

```python
n = 20        # 00010100
i = 2
mask = 1 << i # 00000100
```

### Check a Bit

Use `n & (1 << i)` to check whether the bit at position `i` is set. The result is nonzero when the bit is `1` and zero when it is `0`.

```python
n = 20

if n & (1 << 2):
    print("Bit 2 is set")
else:
    print("Bit 2 is not set")
```

### Set a Bit

Use `n | (1 << i)` to change the bit at position `i` to `1`.

```python
n = 20
n = n | (1 << 1)
print(n)  # 224
```

### Clear a Bit

Use `n & ~(1 << i)` to change the bit at position `i` to `0`.

```python
n = 20
n = n & ~(1 << 2)
print(n)  # 16
```

### Toggle a Bit

Use `n ^ (1 << i)` to change a `0` bit to `1` or a `1` bit to `0`.

```python
n = 20
n = n ^ (1 << 2)
print(n)  # 16

n = n ^ (1 << 2)
print(n)  # 20
```

| Operation | Formula | Description |
|:--|:--|:--|
| Check bit `i` | `n & (1 << i)` | Nonzero if set, otherwise `0` |
| Set bit `i` | `n | (1 << i)` | Changes the bit to `1` |
| Clear bit `i` | `n & ~(1 << i)` | Changes the bit to `0` |
| Toggle bit `i` | `n ^ (1 << i)` | Changes `1` to `0` or `0` to `1` |
   