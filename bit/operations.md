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

## Quick Reference

| Operator | Name | Example | Result |
|:--|:--|:--|--:|
| `&` | AND | `20 & 45` | `4` |
| `\|` | OR | `20 \| 45` | `61` |
| `^` | XOR | `20 ^ 45` | `57` |
| `<<` | Left Shift | `20 << 3` | `160` |
| `>>` | Right Shift | `20 >> 3` | `2` |
| `~` | NOT | `~20` | `-21` |
