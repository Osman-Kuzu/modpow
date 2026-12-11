"""modpow

Huge powers do not fit in memory if you multiply them out. modpow reduces on every step.

Standard library only. No network calls.
"""
def modpow(base, exp, mod):
    if mod <= 0 or exp < 0:
        raise ValueError("domain")
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result

def main():
    print(modpow(2, 10, 1000))
    print(modpow(5, 3, 13))


if __name__ == "__main__":
    main()
