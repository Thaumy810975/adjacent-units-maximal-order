"""Construct adjacent units of maximum order and verify small moduli directly."""

from argparse import ArgumentParser
from functools import cache
from math import gcd, lcm


@cache
def factor(number: int) -> tuple[tuple[int, int], ...]:
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        exponent = 0
        while number % divisor == 0:
            number //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        factors.append((number, 1))
    return tuple(factors)


def exact_order(unit: int, modulus: int, order: int) -> bool:
    return pow(unit, order, modulus) == 1 and all(
        pow(unit, order // prime, modulus) != 1 for prime, _ in factor(order)
    )


@cache
def local_pair(prime: int, exponent: int, reverse_seven: bool) -> int:
    if prime == 3:
        start, left, right = 1, 1, 2
    elif prime == 7:
        start, left, right = (3, 6, 3) if reverse_seven else (2, 3, 6)
    else:
        left = right = prime - 1
        start = next(
            residue for residue in range(1, prime - 1)
            if exact_order(residue, prime, left)
            and exact_order(residue + 1, prime, right)
        )
    if exponent == 1:
        return start
    for digit in range(prime):
        lift = start + prime * digit
        if pow(lift, left, prime**2) != 1 and pow(lift + 1, right, prime**2) != 1:
            return lift
    raise AssertionError("two exclusions cannot use all p lifts")


def construct(modulus: int) -> tuple[int, int] | None:
    """Return a first residue and the common maximum order, when they exist."""
    if modulus < 2:
        raise ValueError("give a modulus of at least 2")
    if modulus % 2 == 0:
        return None
    decomposition = factor(modulus)
    if len(decomposition) == 1 and decomposition[0][0] in (3, 7):
        return None
    reverse_seven = tuple(prime for prime, _ in decomposition) == (3, 7)
    residue = 0
    accumulated_modulus = 1
    maximum_order = 1
    for prime, exponent in decomposition:
        prime_power = prime**exponent
        local = local_pair(prime, exponent, reverse_seven)
        correction = (local - residue) * pow(accumulated_modulus, -1, prime_power)
        residue += accumulated_modulus * (correction % prime_power)
        accumulated_modulus *= prime_power
        maximum_order = lcm(maximum_order, (prime - 1) * prime**(exponent - 1))
    assert 1 <= residue < modulus - 1
    return residue, maximum_order


def brute_order(unit: int, modulus: int) -> int:
    if gcd(unit, modulus) != 1:
        return 0
    value = unit % modulus
    exponent = 1
    while value != 1:
        value = value * unit % modulus
        exponent += 1
    return exponent


def verify() -> None:
    for modulus in range(2, 256):
        orders = [brute_order(x, modulus) for x in range(modulus)]
        pairs = [orders[x] for x in range(1, modulus - 1)
                 if orders[x] > 0 and orders[x] == orders[x + 1]]
        result = construct(modulus)
        assert bool(pairs) == (result is not None), modulus
        if result is not None:
            x, order = result
            assert orders[x] == orders[x + 1] == order == max(orders) == max(pairs)
    print("PASS: direct enumeration of all moduli from 2 through 255")
    positive = 0
    for modulus in range(3, 10002, 2):
        result = construct(modulus)
        if result is not None:
            x, order = result
            assert exact_order(x, modulus, order) and exact_order(x + 1, modulus, order)
            positive += 1
    print(f"PASS: {positive} constructed maximal-order pairs through odd modulus 10001")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--modulus", type=int, help="construct a pair for this modulus")
    arguments = parser.parse_args()
    if arguments.modulus is None:
        verify()
    elif arguments.modulus < 2:
        parser.error("give a modulus of at least 2")
    else:
        result = construct(arguments.modulus)
        if result is None:
            print("No adjacent equal-order units.")
        else:
            x, order = result
            assert exact_order(x, arguments.modulus, order)
            assert exact_order(x + 1, arguments.modulus, order)
            print(f"x={x}, x+1={x+1}, common order={order}")
