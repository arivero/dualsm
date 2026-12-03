#!/usr/bin/env python3
"""Compare soft Higgs responses from a radial one-loop integral and scalar mass eigenvalues."""

from decimal import Decimal, localcontext


def radial_responses(left, right, mixing):
    """Mass in Yukawa times M/(16 pi²) units and the first two normalized derivatives."""
    panels = 4096
    integrals = [0.0, 0.0, 0.0]
    for i in range(panels + 1):
        t = i / panels
        left_factor = t + left * (1-t)
        right_factor = t + right * (1-t)
        off_diagonal = (mixing * (1-t))**2
        determinant = left_factor * right_factor - off_diagonal
        y = off_diagonal / determinant
        simpson = 1 if i in (0, panels) else (4 if i % 2 else 2)
        weight = simpson * t / determinant
        integrals[0] += weight
        integrals[1] += weight * y
        integrals[2] += weight * y**2
    norm, first, second = integrals
    return mixing*norm/(3*panels), 1+2*first/norm, (6*first+8*second)/norm


def loop_function(x):
    return Decimal(1) if x == 1 else x*x.ln()/(x-1)


def eigenvalue_mass(left, right, mixing):
    splitting = ((left-right)**2 + 4*mixing**2).sqrt()
    upper = (left + right + splitting)/2
    lower = (left + right - splitting)/2
    return mixing * (loop_function(upper) - loop_function(lower)) / splitting


def eigenvalue_responses(left, right, mixing):
    with localcontext() as context:
        context.prec = 55
        x, y, z = (Decimal(str(i)) for i in (left, right, mixing))
        step = z * Decimal("1e-9")
        center = eigenvalue_mass(x, y, z)
        plus = eigenvalue_mass(x, y, z+step)
        minus = eigenvalue_mass(x, y, z-step)
        first = z*(plus-minus)/(2*step*center)
        second = z**2*(plus+minus-2*center)/(step**2*center)
        return tuple(float(value) for value in (center, first, second))


def main():
    for left, right, mixing in ((1, 1, 0.25), (1, 1, 0.5), (1, 1, 0.75),
                                (0.5, 2, 0.6), (0.8, 1.8, 0.4)):
        radial = radial_responses(left, right, mixing)
        diagonal = eigenvalue_responses(left, right, mixing)
        assert max(abs(a-b) for a, b in zip(radial, diagonal)) < 2e-10
        mass, kappa, eta = radial
        shift = kappa - 1
        assert eta > 3*shift + 2*shift**2
        print(f"x={left:g} y={right:g} z={mixing:g}: mass={mass:.9f} "
              f"kappa={kappa:.9f} eta={eta:.9f}")

    lower, upper = 0.25, 0.75
    for _ in range(45):
        middle = (lower + upper)/2
        if eigenvalue_responses(1, 1, middle)[1] < 1.10:
            lower = middle
        else:
            upper = middle
    mixing = (lower + upper)/2
    _, kappa, eta = radial_responses(1, 1, mixing)
    assert abs(kappa-1.10) < 2e-10 and abs(eta-0.3505945101) < 2e-10
    print(f"Given kappa=1.10 and x=y=1: z={mixing:.10f}, eta={eta:.10f}")


if __name__ == "__main__":
    main()
