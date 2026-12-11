# modpow

Modular exponentiation by squaring. `base^exp mod m` without building the full power.

```python
import modpow

modpow.modpow(2, 10, 1000)  # 24
modpow.modpow(5, 3, 13)     # 8
```

`python modpow.py` prints:

```
24
8
```

## What it does

The loop squares the base and folds it into the result only when the current bit of the exponent is set, reducing mod `m` on every multiply. A non-positive modulus or a negative exponent raises `ValueError`. Exponent `0` returns `1`, including `modpow(0, 0, m)`, which matches Python's `pow` for a positive modulus.

This is the textbook algorithm. It is not constant-time, so do not use it as a crypto primitive.

## Run the tests

```
python -m unittest test_modpow.py
```

The known case is `2^10 mod 1000 == 24`. The other case is checked against `pow(5, 3, 13)`.

## Limits

No Montgomery form. The timing note above is the whole warning. Standard library only.

MIT.
## Arguments

```
python modpow.py 2 10 1000
```

```
24
```

No arguments still prints both examples above.

This reduction is not constant-time. Do not use it on a secret exponent.
