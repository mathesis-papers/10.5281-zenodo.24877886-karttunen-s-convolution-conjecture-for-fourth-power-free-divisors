from math import gcd, isqrt


def check(limit):
    divisors = [[] for _ in range(limit + 1)]
    for divisor in range(1, limit + 1):
        for number in range(divisor, limit + 1, divisor):
            divisors[number].append(divisor)

    fourth_powers = [base**4 for base in range(2, isqrt(isqrt(limit)) + 1)]
    fourth_power_free = [
        all(number % power for power in fourth_powers)
        for number in range(limit + 1)
    ]
    count_a = [sum(fourth_power_free[d] for d in row) for row in divisors]
    ceiling_h = [sum((len(divisors[d]) + 1) // 2 for d in row) for row in divisors]
    parity_g = [value % 2 for value in ceiling_h]
    inverse_c = [0, 1] + [0] * (limit - 1)
    unit_b = [0] * (limit + 1)
    mobius = [0, 1] + [0] * (limit - 1)
    coprime_pairs = [0] * (limit + 1)
    signed_fourth = [0] * (limit + 1)
    second_inverse = [0, 1] + [0] * (limit - 1)
    second_base = [0, 1] + [0] * (limit - 1)
    for number in range(1, limit + 1):
        proper = divisors[number][:-1]
        if number > 1:
            mobius[number] = -sum(mobius[d] for d in proper)
        coprime_pairs[number] = sum(d * d <= number and gcd(d, number // d) == 1
                                    for d in divisors[number])
        signed_fourth[number] = sum(mobius[number // (d**4)] for d in divisors[number]
                                     if number % (d**4) == 0)
        second_base[number] = sum(len(divisors[number // d]) for d in divisors[number]
                                  if isqrt(d)**2 == d and fourth_power_free[d])
        if number > 1:
            second_inverse[number] = -sum(second_inverse[d] * second_base[number // d]
                                          for d in proper)
    for number in range(1, limit + 1):
        square = number * number
        unit_b[number] = sum(square % factor == 0 for factor in range(1, number + 1))
        if number > 1:
            inverse_c[number] = -sum(
                inverse_c[d] * parity_g[number // d] for d in divisors[number][:-1]
            )
        for left, right, expected in (
            (count_a, parity_g, unit_b[number]),
            (parity_g, inverse_c, int(number == 1)),
            (unit_b, inverse_c, count_a[number]),
            (coprime_pairs, signed_fourth, parity_g[number]),
            (ceiling_h, second_inverse, parity_g[number]),
        ):
            actual = sum(left[d] * right[number // d] for d in divisors[number])
            if actual != expected:
                raise ArithmeticError((number, actual, expected))
    for power in range(2, 9):
        power_free = [False] + [all(number % (base**power) for base in range(2, isqrt(number) + 1)
                                   if base**power <= number) for number in range(1, limit + 1)]
        count_am = [sum(power_free[d] for d in row) for row in divisors]
        parity_gm = [0] * (limit + 1)
        for number in range(1, limit + 1):
            remainder = number
            residues = []
            for prime in divisors[number][1:]:
                if remainder % prime:
                    continue
                exponent = 0
                while remainder % prime == 0:
                    remainder //= prime
                    exponent += 1
                residues.append(exponent % power)
                if remainder == 1:
                    break
            parity_gm[number] = int(all(value <= 1 for value in residues) and sum(residues) % 2 == 0)
            actual = sum(count_am[d] * parity_gm[number // d] for d in divisors[number])
            if actual != unit_b[number] or (power == 4 and parity_gm[number] != parity_g[number]):
                raise ArithmeticError((power, number, actual, unit_b[number]))
    print(f"Integer check: a*g=b, g*c=delta, b*c=a, both A369255 convolutions, "
          f"and a_m*g_m=b for 2 <= m <= 8, all for 1 <= n <= {limit}.")


if __name__ == '__main__':
    check(4096)
