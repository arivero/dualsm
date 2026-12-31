"""Leading finite-volume check for the pion contribution in papers/neutron-supercharges/README.md.

This is a fixed-order diagnostic, using physical gA,Fpi as leading proxies.
The inputs do not include nucleon masses. Distances are in fm, masses in MeV.
At fixed action take the pion mass in the largest box as a proxy for infinity.
Report every same-bare-mass volume relative to the largest. Do not mix retuned
ensembles or infer a covariance from marginal errors.
"""
from itertools import product
from math import exp, pi, sqrt, fsum
import argparse

HBARC = 197.3269804
G = 1.27
F = 92.2


def shape(z, nmax=14):
    if z <= 0:
        raise ValueError("positive product m_pi L required")
    total = []
    for nx, ny, nz in product(range(nmax+1), repeat=3):
        vec = (nx, ny, nz)
        if not any(vec):
            continue
        x = z*sqrt(nx*nx+ny*ny+nz*nz)
        total.append(2**sum(i != 0 for i in vec)*exp(-x)/x)
    # Omitted cubic shells max|n_i|=j contain 24j²+2 points with |n|>=j.
    j = nmax+1
    r = exp(-z)
    tail = (24+2/j**2)*r**j*(j/(1-r)+r/(1-r)**2)/z
    return fsum(total), tail


def report(mpi, lengths):
    c3 = -3*G**2/(32*pi*F**2)
    print("reference c3 [GeV^-2]", 1e6*c3)
    print("L[fm]  mpiL   leading shift [MeV]   vs largest [MeV]   shell bound [MeV]")
    base, err0 = shape(mpi*max(lengths)/HBARC)
    for length in sorted(lengths):
        z = mpi*length/HBARC
        coeff, err = shape(z)
        more, _ = shape(z, 22)
        assert abs(coeff-more) <= err+1e-14
        factor = -c3*mpi**3
        print(f"{length:.6f}  {z:.5f}  {factor*coeff:.7f}  "
              f"{factor*(coeff-base):.7f}  {factor*(err+err0):.2e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mpi", type=float)
    parser.add_argument("L", type=float, nargs="+")
    args = parser.parse_args()
    report(args.mpi, args.L)
