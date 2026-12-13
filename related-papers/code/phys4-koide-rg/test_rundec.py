#!/usr/bin/env python3
"""
test_rundec.py — Validate CRunDec against AHS Table 2.

CRunDec provides high-precision QCD running of quark masses.
Limitation: nf=6 running is buggy in rundec 0.7; we use nf=5.
This means top-quark threshold and EW/Yukawa corrections are missing.

We validate by comparing the pure QCD running factor to AHS,
and quantify what EW+Yukawa corrections contribute.
"""
import rundec
import numpy as np

crd = rundec.CRunDec()
asMZ = 0.1181
MZ = 91.1876

# AHS Yukawa couplings at 4 scales
ahs = {
    'u':   [7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6],
    'c':   [3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3],
    't':   [0.967,   0.788,   0.646,   0.445],
    'd':   [1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5],
    's':   [3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4],
    'b':   [1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2],
    'e':   [2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6],
    'mu':  [5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4],
    'tau': [0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2],
}
scales_gev = [91.2, 1e3, 1e4, 1e7]
scale_names = ['M_Z', '1 TeV', '10 TeV', '10^7 GeV']

print("=" * 80)
print("CRunDec (QCD-only, nf=5) validation against AHS multi-loop SM")
print("=" * 80)

# Run QCD mass factor from M_Z to each scale (nf=5, 4-loop)
print(f"\n{'Scale':>12s}  {'as(mu)':>8s}  {'QCD ratio':>10s}", end="")
for q in ['u', 'c', 'd', 's', 'b']:
    print(f"  {'AHS '+q:>8s}", end="")
print(f"  {'EW+Yuk':>8s}")
print("-" * 90)

for i, (mu, name) in enumerate(zip(scales_gev, scale_names)):
    if mu < 91.2:
        continue
    a_s = crd.AlphasExact(asMZ, MZ, mu, 4, 5)
    qcd_ratio = crd.mMS2mMS(1.0, asMZ, a_s, 4, 5)

    ahs_ratios = {}
    for q in ['u', 'c', 'd', 's', 'b']:
        ahs_ratios[q] = ahs[q][i] / ahs[q][0]

    # Average AHS ratio for light quarks (u,c,d,s)
    avg_light = np.mean([ahs_ratios[q] for q in ['u', 'c', 'd', 's']])
    ew_yuk = (avg_light / qcd_ratio - 1) * 100

    row = f"{name:>12s}  {a_s:8.6f}  {qcd_ratio:10.6f}"
    for q in ['u', 'c', 'd', 's', 'b']:
        row += f"  {ahs_ratios[q]:8.6f}"
    row += f"  {ew_yuk:+7.2f}%"
    print(row)

print("\nColumns: CRunDec QCD ratio = m(mu)/m(MZ) from pure QCD.")
print("AHS ratios = y(mu)/y(MZ) from full SM multi-loop running.")
print("EW+Yuk = fractional difference (what CRunDec misses).")

# Detailed analysis
print("\n" + "=" * 80)
print("ANALYSIS")
print("=" * 80)

# At 1 TeV
mu = 1e3
a_s = crd.AlphasExact(asMZ, MZ, mu, 4, 5)
qcd_1tev = crd.mMS2mMS(1.0, asMZ, a_s, 4, 5)

print(f"\nAt 1 TeV:")
print(f"  QCD-only mass ratio (nf=5, 4-loop): {qcd_1tev:.6f}")
print(f"  AHS light quark average:            {np.mean([ahs[q][1]/ahs[q][0] for q in ['u','c','d','s']]):.6f}")
print(f"  AHS b quark:                        {ahs['b'][1]/ahs['b'][0]:.6f}")
print(f"  AHS lepton (tau):                   {ahs['tau'][1]/ahs['tau'][0]:.6f}")
print(f"\n  Missing contributions (AHS has, CRunDec doesn't):")
print(f"    - EW gauge corrections: O(alpha_1, alpha_2) ~ few %")
print(f"    - Top Yukawa: y_t^2/(16pi^2) ~ 0.6% per decade")
print(f"    - nf=6 threshold at mt (nf=5->6 matching)")
print(f"    - 2-loop Yukawa terms")

# Can we correct for nf threshold?
# Leading-order: going from nf=5 to nf=6 at mt changes beta_0
# beta_0(5) = 23/3, beta_0(6) = 7
# The mass anomalous dimension gamma_0 = 8 for all nf
# So m(mu)/m(mt) ~ (as(mu)/as(mt))^(gamma_0/(2*beta_0))
# With nf=6: exponent = 8/(2*7) = 4/7
# With nf=5: exponent = 8/(2*23/3) = 12/23

# Manual nf=6 correction from mt to 1 TeV:
mt = 172.69
as_mt = crd.AlphasExact(asMZ, MZ, mt, 4, 5)
qcd_mz_to_mt = crd.mMS2mMS(1.0, asMZ, as_mt, 4, 5)

# For nf=6 above mt, use LO formula
# as(1TeV, nf=6) from 1-loop: 1/as = 1/as(mt) + 7/(2pi)*log(1000/mt)
as_1tev_lo = 1.0 / (1.0/as_mt + 7.0/(2*np.pi)*np.log(1000/mt))
gamma0 = 8.0
beta0_6 = 7.0
mass_ratio_mt_1tev = (as_1tev_lo / as_mt)**(gamma0 / (2*beta0_6))

corrected = qcd_mz_to_mt * mass_ratio_mt_1tev
print(f"\n  Corrected (nf=5 to mt, then LO nf=6 to 1 TeV):")
print(f"    m(MZ->mt, nf=5):     {qcd_mz_to_mt:.6f}")
print(f"    m(mt->1TeV, nf=6,LO): {mass_ratio_mt_1tev:.6f}")
print(f"    Total:                {corrected:.6f}")
print(f"    AHS light avg:        {np.mean([ahs[q][1]/ahs[q][0] for q in ['u','c','d','s']]):.6f}")
print(f"    Residual (EW+Yuk):    {(np.mean([ahs[q][1]/ahs[q][0] for q in ['u','c','d','s']])/corrected-1)*100:+.2f}%")

print(f"\n  For b quark specifically (has extra y_t correction):")
print(f"    AHS b ratio:          {ahs['b'][1]/ahs['b'][0]:.6f}")
print(f"    vs corrected QCD:     {corrected:.6f}")
print(f"    Extra b suppression:  {(ahs['b'][1]/ahs['b'][0]/corrected-1)*100:+.2f}%")
print(f"    (from 3/2 y_t^2 in beta(y_b))")

# === Koide check with CRunDec-corrected masses ===
print("\n" + "=" * 80)
print("KOIDE CHECK: Using CRunDec for pure-QCD running")
print("=" * 80)

def koide_inv(m1, m2, m3):
    s = 1/m1 + 1/m2 + 1/m3
    sq = 1/np.sqrt(m1) + 1/np.sqrt(m2) + 1/np.sqrt(m3)
    return s / sq**2

# Run d,s,b from M_Z to 1 TeV using CRunDec QCD factor
# Then add EW+Yukawa correction from AHS
for mu_target, idx, name in [(1e3, 1, '1 TeV'), (1e4, 2, '10 TeV')]:
    a_s = crd.AlphasExact(asMZ, MZ, mu_target, 4, 5)
    qcd_r = crd.mMS2mMS(1.0, asMZ, a_s, 4, 5)

    # QCD-only Koide (same ratio for d,s,b)
    yd_qcd = ahs['d'][0] * qcd_r
    ys_qcd = ahs['s'][0] * qcd_r
    yb_qcd = ahs['b'][0] * qcd_r
    K_qcd = koide_inv(yd_qcd, ys_qcd, yb_qcd)

    # AHS Koide
    K_ahs = koide_inv(ahs['d'][idx], ahs['s'][idx], ahs['b'][idx])

    print(f"\n  mu = {name}:")
    print(f"    K_inv(d,s,b) QCD-only: {K_qcd:.8f}  delta = {(K_qcd-2/3)/(2/3)*100:+.4f}%")
    print(f"    K_inv(d,s,b) AHS:      {K_ahs:.8f}  delta = {(K_ahs-2/3)/(2/3)*100:+.4f}%")
    print(f"    NOTE: QCD-only K is CONSTANT (universal running cancels in ratio)!")
    print(f"    The AHS difference comes entirely from EW+Yukawa corrections.")

print(f"\n  KEY INSIGHT: Pure QCD running PRESERVES inverse Koide exactly.")
print(f"  The 1 TeV crossing is driven by EW and Yukawa corrections,")
print(f"  specifically the differential running of d,s,b due to")
print(f"  SU(2)_L and U(1)_Y couplings + y_t^2 correction to y_b.")
