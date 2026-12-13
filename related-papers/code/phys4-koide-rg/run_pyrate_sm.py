#!/usr/bin/env python3
"""
run_pyrate_sm.py — Run SM 2-loop RGEs from M_Z to M_Planck using PyR@TE 3.

Uses AHS Table 2 values at M_Z as initial conditions.
Diagonal Yukawa matrices (no CKM mixing — negligible for Koide).
"""
import sys
sys.path.append('/tmp/pyrate/results/SM/PythonOutput')

import numpy as np
from SM import RGEsolver

MZ = 91.1876
M_Planck = 2.4e18

# t = log(mu/M_Z), so tmax = log(M_Pl/M_Z)
tmax = np.log(M_Planck / MZ)
print(f"Running from M_Z = {MZ} GeV to M_Pl = {M_Planck:.1e} GeV")
print(f"t range: 0 to {tmax:.2f}")

rge = RGEsolver('sm_ahs', tmin=0, tmax=tmax, initialScale=0)

# 2-loop for everything
rge.loops = {
    'GaugeCouplings': 2,
    'Yukawas': 2,
    'QuarticTerms': 2,
    'ScalarMasses': 2,
    'Vevs': 2
}

# === Gauge couplings at M_Z ===
# GUT-normalised g1 (PyR@TE SM.model already has sqrt(5/3) substitution)
# alpha_1(MZ) = 0.01017 (GUT normalised: alpha_1 = (5/3) * alpha_Y)
# g1 = sqrt(4*pi*alpha_1) with GUT normalisation already in model
# Actually, the SM.model substitution is: g1 : sqrt(5/3) * g1
# So the INPUT g1 is the HYPERCHARGE coupling g' (not GUT normalised)
# g'^2/(4pi) = alpha_Y = 0.01017 / (5/3) = 0.01017 * 3/5
# Wait — the substitution means the RGEs use g1_GUT = sqrt(5/3)*g1_input
# So we input g1 = g' = sqrt(4*pi*alpha_Y), then the code multiplies by sqrt(5/3)
# alpha_Y = sin^2(theta_W)*alpha_em / cos^2(theta_W) ...
# Let me just use standard values:
# g' = sqrt(4*pi*alpha_Y), g2 = sqrt(4*pi*alpha_2), g3 = sqrt(4*pi*alpha_3)
# alpha_em = 1/127.9, sin^2(theta_W) = 0.2312
# alpha_2 = alpha_em/sin^2(theta_W) = 0.03378
# alpha_Y = alpha_em/cos^2(theta_W) = alpha_em/(1-sin^2(theta_W)) = 0.01017
# BUT the model has g1 : sqrt(5/3) * g1, so the code applies GUT normalisation.
# We should input the UN-normalised g' and let the code normalise.

# Actually, looking at the model file more carefully:
# The substitution is "g1 : sqrt(5/3) * g1" which means
# g1_RGE = sqrt(5/3) * g1_input
# So if we want g1_GUT = sqrt(4*pi*0.01017*5/3) ≈ 0.462
# we input g1 = sqrt(4*pi*0.01017) ≈ 0.358

alpha_Y = 0.01017   # MS-bar at M_Z
alpha_2 = 0.03378
alpha_3 = 0.1181

# With the sqrt(5/3) substitution, we input the UNnormalised hypercharge coupling
rge.g1.initialValue = np.sqrt(4*np.pi*alpha_Y)  # g' ≈ 0.358
rge.g2.initialValue = np.sqrt(4*np.pi*alpha_2)  # g_2 ≈ 0.651
rge.g3.initialValue = np.sqrt(4*np.pi*alpha_3)  # g_3 ≈ 1.219

# === Yukawa couplings at M_Z (AHS Table 2, diagonal) ===
rge.Yu.initialValue = [[7.04e-6, 0, 0],
                        [0, 3.56e-3, 0],
                        [0, 0, 0.967]]

rge.Yd.initialValue = [[1.54e-5, 0, 0],
                        [0, 3.06e-4, 0],
                        [0, 0, 1.630e-2]]

rge.Ye.initialValue = [[2.777e-6, 0, 0],
                        [0, 5.850e-4, 0],
                        [0, 0, 0.9938e-2]]

# Quartic coupling (approximate, SM value at M_Z)
# lambda = m_h^2 / (2*v^2) ≈ (125)^2 / (2*246^2) ≈ 0.129
rge.lambda_.initialValue = 0.129

# Scalar mass (doesn't affect Yukawa running much)
rge.mu.initialValue = -(88.4)**2  # ~ -m_h^2/2

# VEV
rge.v.initialValue = 246.22

# Solve
print("Solving 2-loop SM RGEs...")
rge.solve(Npoints=3000)
print("Done!")

# Extract results — solutions is a dict with keys like 'g1', 'Yu_{11}', etc.
t_arr = rge.tList
mu_arr = MZ * np.exp(t_arr)

sol = rge.solutions
g1_arr = sol['g1']
g2_arr = sol['g2']
g3_arr = sol['g3']

yu = sol['Yu_{11}']
yc = sol['Yu_{22}']
yt = sol['Yu_{33}']
yd = sol['Yd_{11}']
ys = sol['Yd_{22}']
yb = sol['Yd_{33}']
ye = sol['Ye_{11}']
ymu = sol['Ye_{22}']
ytau = sol['Ye_{33}']

# === Koide functions ===
def koide(m1, m2, m3):
    return (m1+m2+m3)/(np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2

def koide_inv(m1, m2, m3):
    return koide(1/m1, 1/m2, 1/m3)

def koide_s(m1,m2,m3,s1,s2,s3):
    return (m1+m2+m3)/(s1*np.sqrt(m1)+s2*np.sqrt(m2)+s3*np.sqrt(m3))**2

def rho(K): return 3*K-1

# Compute Koide ratios
n = len(mu_arr)
rho_lep = np.array([rho(koide(ye[i],ymu[i],ytau[i])) for i in range(n)])
rho_inv_d = np.array([rho(koide_inv(yd[i],ys[i],yb[i])) for i in range(n)])
rho_inv_chain = np.array([rho(koide_s(1/ys[i],1/yc[i],1/yt[i],1,1,-1)) for i in range(n)])
rho_tbt = np.array([rho(koide(yt[i],yb[i],ytau[i])) for i in range(n)])

# === Print key values ===
print("\n" + "=" * 80)
print("PyR@TE 2-loop SM: ρ = ⟨z²⟩/z₀² at key scales")
print("=" * 80)

for target, name in [(MZ,'M_Z'),(1e3,'1 TeV'),(1e4,'10 TeV'),
                       (1e7,'10^7'),(2e16,'M_GUT'),(2.4e18,'M_Pl')]:
    idx = np.argmin(np.abs(mu_arr - target))
    K_l = koide(ye[idx],ymu[idx],ytau[idx])
    K_d = koide_inv(yd[idx],ys[idx],yb[idx])
    K_ch = koide_s(1/ys[idx],1/yc[idx],1/yt[idx],1,1,-1)
    K_tb = koide(yt[idx],yb[idx],ytau[idx])
    pct = lambda K: (K-2/3)/(2/3)*100
    print(f"\nμ = {name} ({mu_arr[idx]:.2e} GeV):")
    print(f"  K(e,μ,τ)           ρ={3*K_l-1:.6f}  δ={pct(K_l):+.4f}%")
    print(f"  K⁻¹(d,s,b)         ρ={3*K_d-1:.6f}  δ={pct(K_d):+.4f}%")
    print(f"  K(1/s,1/c,1/t)±    ρ={3*K_ch-1:.6f}  δ={pct(K_ch):+.4f}%")
    print(f"  K(t,b,τ)           ρ={3*K_tb-1:.6f}  δ={pct(K_tb):+.4f}%")

# === Compare to AHS ===
print("\n" + "=" * 80)
print("Comparison: PyR@TE 2-loop vs AHS multi-loop")
print("=" * 80)

ahs_scales = [91.2, 1e3, 1e4, 1e7]
ahs = {
    'yd': [1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5],
    'ys': [3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4],
    'yb': [1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2],
    'ye': [2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6],
    'ymu': [5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4],
    'ytau': [0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2],
}

for i_s, (mu_s, name_s) in enumerate(zip(ahs_scales, ['M_Z','1 TeV','10 TeV','10^7'])):
    idx = np.argmin(np.abs(mu_arr - mu_s))
    K_pyrate = koide_inv(yd[idx], ys[idx], yb[idx])
    K_ahs = koide_inv(ahs['yd'][i_s], ahs['ys'][i_s], ahs['yb'][i_s])
    pct = lambda K: (K-2/3)/(2/3)*100
    print(f"  μ={name_s:>8s}: K⁻¹(d,s,b) PyR@TE={pct(K_pyrate):+.4f}%  AHS={pct(K_ahs):+.4f}%  "
          f"diff={pct(K_pyrate)-pct(K_ahs):+.4f}%")

# === Find crossings ===
print("\n" + "=" * 80)
print("Crossings of ρ = 1")
print("=" * 80)

for name, zr in [("K(e,μ,τ)", rho_lep),
                  ("K⁻¹(d,s,b)", rho_inv_d),
                  ("K(1/s,1/c,1/t)[+,+,-]", rho_inv_chain),
                  ("K(t,b,τ)", rho_tbt)]:
    crossings = []
    for i in range(n-1):
        if (zr[i]-1)*(zr[i+1]-1) < 0:
            frac = (1-zr[i])/(zr[i+1]-zr[i])
            mc = mu_arr[i]*(mu_arr[i+1]/mu_arr[i])**frac
            crossings.append(mc)
    if crossings:
        for mc in crossings:
            print(f"  {name:30s}: ρ=1 at μ = {mc:.0f} GeV")
    else:
        idx = np.argmin(np.abs(zr-1))
        print(f"  {name:30s}: no crossing. Closest ρ={zr[idx]:.6f} at μ={mu_arr[idx]:.1e} GeV")

# === Save data ===
np.savez('data/pyrate_sm_2loop.npz',
         mu=mu_arr, t=t_arr,
         yu=yu, yc=yc, yt=yt,
         yd=yd, ys=ys, yb=yb,
         ye=ye, ymu=ymu, ytau=ytau,
         g1=g1_arr, g2=g2_arr, g3=g3_arr,
         rho_lep=rho_lep, rho_inv_d=rho_inv_d,
         rho_inv_chain=rho_inv_chain, rho_tbt=rho_tbt)
print("\nSaved data/pyrate_sm_2loop.npz")

# === 1-loop backward extrapolation from M_Z to 10 GeV ===
from scipy.integrate import solve_ivp

# 1-loop SM beta functions for Yukawas (backward from M_Z)
def beta_1loop(t, y_vec):
    """1-loop SM beta functions. t = log(mu/M_Z), running backward (t < 0)."""
    yu_, yc_, yt_, yd_, ys_, yb_, ye_, ymu_, ytau_, g1_, g2_, g3_ = y_vec

    # Traces
    Tu = yu_**2 + yc_**2 + yt_**2
    Td = yd_**2 + ys_**2 + yb_**2
    Te = ye_**2 + ymu_**2 + ytau_**2
    T = 3*Tu + 3*Td + Te

    fac = 1/(16*np.pi**2)

    # Up-type quarks: dy/dt = y * [3/2 y² + T - (17/20 g1² + 9/4 g2² + 8 g3²)]
    gauge_u = 17/20*g1_**2 + 9/4*g2_**2 + 8*g3_**2
    dyu = fac * yu_ * (3/2*yu_**2 + T - gauge_u)
    dyc = fac * yc_ * (3/2*yc_**2 + T - gauge_u)
    dyt = fac * yt_ * (3/2*yt_**2 + T - gauge_u)

    # Down-type quarks
    gauge_d = 1/4*g1_**2 + 9/4*g2_**2 + 8*g3_**2
    dyd = fac * yd_ * (3/2*yd_**2 + T - gauge_d)
    dys = fac * ys_ * (3/2*ys_**2 + T - gauge_d)
    dyb = fac * yb_ * (3/2*yb_**2 + T - gauge_d)

    # Leptons
    gauge_e = 9/4*g1_**2 + 9/4*g2_**2
    dye   = fac * ye_   * (3/2*ye_**2   + T - gauge_e)
    dymu  = fac * ymu_  * (3/2*ymu_**2  + T - gauge_e)
    dytau = fac * ytau_ * (3/2*ytau_**2 + T - gauge_e)

    # Gauge couplings
    dg1 = fac * g1_**3 * 41/10
    dg2 = fac * g2_**3 * (-19/6)
    dg3 = fac * g3_**3 * (-7)

    return [dyu, dyc, dyt, dyd, dys, dyb, dye, dymu, dytau, dg1, dg2, dg3]

# Initial conditions at M_Z
y0_back = [yu[0], yc[0], yt[0], yd[0], ys[0], yb[0],
           ye[0], ymu[0], ytau[0], g1_arr[0], g2_arr[0], g3_arr[0]]

t_low = np.log(10.0 / MZ)  # negative, ~-2.2
sol_back = solve_ivp(beta_1loop, [0, t_low], y0_back,
                     t_eval=np.linspace(0, t_low, 200),
                     rtol=1e-10, atol=1e-12)

mu_back = MZ * np.exp(sol_back.t)
yu_b, yc_b, yt_b, yd_b, ys_b, yb_b = sol_back.y[:6]
ye_b, ymu_b, ytau_b = sol_back.y[6:9]

rho_lep_back = np.array([rho(koide(ye_b[i],ymu_b[i],ytau_b[i])) for i in range(len(mu_back))])
rho_inv_d_back = np.array([rho(koide_inv(yd_b[i],ys_b[i],yb_b[i])) for i in range(len(mu_back))])
rho_inv_chain_back = np.array([rho(koide_s(1/ys_b[i],1/yc_b[i],1/yt_b[i],1,1,-1)) for i in range(len(mu_back))])
rho_tbt_back = np.array([rho(koide(yt_b[i],yb_b[i],ytau_b[i])) for i in range(len(mu_back))])

print(f"Backward extrapolation: {MZ:.1f} GeV -> {mu_back[-1]:.1f} GeV")

# === Plot ===
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 1, figsize=(10, 6.5))

# Forward (2-loop PyR@TE): solid lines
ax.semilogx(mu_arr, rho_lep, color='#2166ac', linewidth=2.5,
            label=r'$K(e,\mu,\tau)$ [PyR@TE 2-loop]')
ax.semilogx(mu_arr, rho_inv_d, color='#d73027', linewidth=2.5,
            label=r'$K^{-1}(d,s,b)$ [PyR@TE 2-loop]')
ax.semilogx(mu_arr, rho_inv_chain, color='#f46d43', linewidth=2.0, linestyle='--',
            label=r'$K(1/s,1/c,1/t)_{(+,+,-)}$ [PyR@TE 2-loop]')
ax.semilogx(mu_arr, rho_tbt, color='#7b3294', linewidth=1.5, linestyle=':',
            label=r'$K(t,b,\tau)$ [PyR@TE 2-loop]')

# Backward (1-loop): dashed lines (below M_Z)
ax.semilogx(mu_back, rho_lep_back, color='#2166ac', linewidth=2.5, linestyle='--', alpha=0.6)
ax.semilogx(mu_back, rho_inv_d_back, color='#d73027', linewidth=2.5, linestyle='--', alpha=0.6)
ax.semilogx(mu_back, rho_inv_chain_back, color='#f46d43', linewidth=2.0, linestyle='--', alpha=0.6)
ax.semilogx(mu_back, rho_tbt_back, color='#7b3294', linewidth=1.5, linestyle='--', alpha=0.6)

# AHS data points for comparison (all 4 tuples)
ahs['yu'] = [7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6]
ahs['yc'] = [3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3]
ahs['yt'] = [0.967, 0.788, 0.646, 0.445]
for i_s, mu_s in enumerate(ahs_scales):
    K_ahs_l = koide(ahs['ye'][i_s], ahs['ymu'][i_s], ahs['ytau'][i_s])
    K_ahs_d = koide_inv(ahs['yd'][i_s], ahs['ys'][i_s], ahs['yb'][i_s])
    K_ahs_tbt = koide(ahs['yt'][i_s], ahs['yb'][i_s], ahs['ytau'][i_s])
    K_ahs_ch = koide_s(1/ahs['ys'][i_s], 1/ahs['yc'][i_s], 1/ahs['yt'][i_s], 1, 1, -1)
    ax.plot(mu_s, 3*K_ahs_l-1, 's', color='#2166ac', markersize=8,
            zorder=10, markeredgecolor='black', markeredgewidth=0.5)
    ax.plot(mu_s, 3*K_ahs_d-1, 's', color='#d73027', markersize=8,
            zorder=10, markeredgecolor='black', markeredgewidth=0.5)
    ax.plot(mu_s, 3*K_ahs_tbt-1, 's', color='#7b3294', markersize=8,
            zorder=10, markeredgecolor='black', markeredgewidth=0.5)
    ax.plot(mu_s, 3*K_ahs_ch-1, 's', color='#f46d43', markersize=8,
            zorder=10, markeredgecolor='black', markeredgewidth=0.5)

ax.axhline(1.0, color='black', linewidth=1, alpha=0.4)
ax.fill_between([10, M_Planck], 0.998, 1.002, color='gold', alpha=0.15)

for s, lbl in [(MZ, r'$M_Z$'), (1e3,'1 TeV'),(2e16,r'$M_{\rm GUT}$')]:
    ax.axvline(s, color='gray', linestyle=':', alpha=0.2)
    ax.text(s*1.2, 1.047, lbl, fontsize=8, color='gray')

ax.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax.set_ylabel(r'$\rho = \langle z_i^2\rangle / z_0^2 = 3K - 1$', fontsize=13)
ax.set_title(r'PyR@TE 2-loop SM vs AHS multi-loop (squares)', fontsize=14)
ax.legend(fontsize=9, loc='upper left')
ax.set_xlim(10, M_Planck)
ax.set_ylim(0.955, 1.055)

plt.tight_layout()
plt.savefig('figures/pyrate_2loop.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/pyrate_2loop.png', dpi=150, bbox_inches='tight')
print("Saved figures/pyrate_2loop.{pdf,png}")
