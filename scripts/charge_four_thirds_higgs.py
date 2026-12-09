#!/usr/bin/env python3
"""Higgs amplitudes in the heavy charge-4/3 limit of the weak embedding."""

import argparse
from math import asin, sqrt


def higgs_amplitudes(projection=1.0, kappa_t=1.0, kappa_w=1.0, soft_ratio=None):
    """projection = (v/v_u) times the H_u component of the normalized 125 GeV state.

    The scalar option adds two unmixed complex partners per Dirac fermion,
    with m_scalar^2 = m_fermion^2 + m_soft^2 and a common m_soft/m_fermion.
    The reference SM amplitudes retain the top and W loops.
    """
    mt, mw, mh = 172.60, 80.3625, 125.20
    t = (mh / (2 * mt))**2
    w = (mh / (2 * mw))**2
    top = 2 * (t + (t - 1) * asin(sqrt(t))**2) / t**2
    vector = -(2*w*w + 3*w + 3*(2*w - 1)*asin(sqrt(w))**2) / w**2
    scalar_weight = 0 if soft_ratio is None else 0.5 / (1 + soft_ratio**2)
    exotic = (4 / 3) * 4 * projection * (1 + scalar_weight)
    gluon = (kappa_t * top + exotic) / top
    sm_photon = vector + 3 * (2/3)**2 * top
    photon = (kappa_w * vector + 3*(2/3)**2 * kappa_t * top
              + 3*(4/3)**2 * exotic) / sm_photon
    return top, vector, gluon, photon


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--projection", type=float, default=1.0)
    parser.add_argument("--kappa-t", type=float, default=1.0)
    parser.add_argument("--kappa-w", type=float, default=1.0)
    parser.add_argument("--soft-ratio", type=float, help="include both scalar partners")
    args = parser.parse_args()
    top, vector, gluon, photon = higgs_amplitudes(
        args.projection, args.kappa_t, args.kappa_w, args.soft_ratio)
    print(f"A_top = {top:.6f}, A_W = {vector:.6f}")
    print(f"kappa_g = {gluon:.5f}, kappa_gamma = {photon:.5f}")
