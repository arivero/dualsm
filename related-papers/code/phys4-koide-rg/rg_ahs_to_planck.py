#!/usr/bin/env python3
"""
rg_ahs_to_planck.py — Hybrid AHS + 1-loop RG to Planck scale.

Strategy:
  - M_Z to 10^7 GeV: use AHS Table 2 data (multi-loop, proper thresholds)
    interpolated log-linearly in Yukawa couplings.
  - 10^7 GeV to M_Planck: run 1-loop SM RGEs from AHS boundary conditions.

This preserves AHS's multi-loop precision where thresholds matter (m_b, m_t)
and uses simple running where it's sufficient (no thresholds above 10^7 GeV).

Plots ⟨z_i²⟩/z₀² = 3K - 1 for interesting Koide tuples.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import interp1d
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ========================================================
# AHS Table 2: SM MS-bar Yukawa couplings at 4 scales
# (Antusch-Hinze-Saad, arXiv:2510.01312)
# ========================================================
ahs_mu = np.array([91.1876, 1e3, 1e4, 1e7])  # GeV
ahs_t  = np.log(ahs_mu / 91.1876)  # RG "time"

# Yukawa couplings (dimensionless)
ahs_data = {
    'yu':   np.array([7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6]),
    'yc':   np.array([3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3]),
    'yt':   np.array([0.967,   0.788,   0.646,   0.445]),
    'yd':   np.array([1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5]),
    'ys':   np.array([3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4]),
    'yb':   np.array([1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2]),
    'ye':   np.array([2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6]),
    'ymu':  np.array([5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4]),
    'ytau': np.array([0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2]),
}

# AHS gauge couplings (approximate, for RG above 10^7)
# At M_Z:
g1_MZ = np.sqrt(4 * np.pi * 0.01017 * 5/3)  # GUT normalised
g2_MZ = np.sqrt(4 * np.pi * 0.03378)
g3_MZ = np.sqrt(4 * np.pi * 0.1181)

# ========================================================
# Build interpolators for AHS regime (M_Z to 10^7)
# ========================================================
# Interpolate log(y) vs log(mu) — smoother than linear in y
ahs_log_mu = np.log(ahs_mu)
interp = {}
for key, vals in ahs_data.items():
    interp[key] = interp1d(ahs_log_mu, np.log(vals),
                           kind='cubic', fill_value='extrapolate')

def ahs_yukawas(mu_gev):
    """Get AHS-interpolated Yukawas at scale mu (GeV)."""
    lm = np.log(mu_gev)
    return {k: np.exp(f(lm)) for k, f in interp.items()}

# ========================================================
# 1-loop SM RGEs (above all thresholds)
# ========================================================
b_SM = np.array([41.0/10, -19.0/6, -7.0])

def sm_rge(t, y):
    g1, g2, g3 = y[0], y[1], y[2]
    yu, yc, yt = y[3], y[4], y[5]
    yd, ys, yb = y[6], y[7], y[8]
    ye, ymu, ytau = y[9], y[10], y[11]
    fac = 1.0 / (16 * np.pi**2)

    dg1 = fac * b_SM[0] * g1**3
    dg2 = fac * b_SM[1] * g2**3
    dg3 = fac * b_SM[2] * g3**3

    T = 3*(yu**2 + yc**2 + yt**2 + yd**2 + ys**2 + yb**2) + \
        ye**2 + ymu**2 + ytau**2
    G_u = 17.0/20*g1**2 + 9.0/4*g2**2 + 8.0*g3**2
    G_d = 1.0/4*g1**2 + 9.0/4*g2**2 + 8.0*g3**2
    G_e = 9.0/4*g1**2 + 9.0/4*g2**2

    dyu = fac * yu * (3.0/2*yu**2 + 3.0/2*yd**2 - G_u + T)
    dyc = fac * yc * (3.0/2*yc**2 + 3.0/2*ys**2 - G_u + T)
    dyt = fac * yt * (3.0/2*yt**2 + 3.0/2*yb**2 - G_u + T)
    dyd = fac * yd * (3.0/2*yd**2 + 3.0/2*yu**2 - G_d + T)
    dys = fac * ys * (3.0/2*ys**2 + 3.0/2*yc**2 - G_d + T)
    dyb = fac * yb * (3.0/2*yb**2 + 3.0/2*yt**2 - G_d + T)
    dye = fac * ye * (3.0/2*ye**2 - G_e + T)
    dymu = fac * ymu * (3.0/2*ymu**2 - G_e + T)
    dytau = fac * ytau * (3.0/2*ytau**2 - G_e + T)

    return [dg1, dg2, dg3, dyu, dyc, dyt, dyd, dys, dyb, dye, dymu, dytau]

# ========================================================
# Run gauge couplings from M_Z to 10^7 (for matching)
# ========================================================
MZ = 91.1876
t_match = np.log(1e7 / MZ)
sol_g = solve_ivp(sm_rge, (0, t_match),
    [g1_MZ, g2_MZ, g3_MZ] + [ahs_data[k][0] for k in
     ['yu','yc','yt','yd','ys','yb','ye','ymu','ytau']],
    method='RK45', rtol=1e-10, atol=1e-12)
g1_10_7 = sol_g.y[0, -1]
g2_10_7 = sol_g.y[1, -1]
g3_10_7 = sol_g.y[2, -1]

# ========================================================
# Run 1-loop from 10^7 to M_Planck
# ========================================================
M_Planck = 2.4e18
t_start_high = np.log(1e7 / MZ)
t_end_high = np.log(M_Planck / MZ)

# Initial conditions at 10^7: AHS Yukawas + 1-loop gauge couplings
y0_high = [g1_10_7, g2_10_7, g3_10_7]
for k in ['yu','yc','yt','yd','ys','yb','ye','ymu','ytau']:
    y0_high.append(ahs_data[k][-1])  # AHS value at 10^7

t_eval_high = np.linspace(t_start_high, t_end_high, 2000)
sol_high = solve_ivp(sm_rge, (t_start_high, t_end_high), y0_high,
                     t_eval=t_eval_high, method='RK45',
                     rtol=1e-10, atol=1e-12)
mu_high = MZ * np.exp(sol_high.t)

# ========================================================
# Build AHS low-energy arrays (M_Z to 10^7)
# ========================================================
t_eval_low = np.linspace(0, t_match, 1000)
mu_low = MZ * np.exp(t_eval_low)

yuk_low = {}
for k in ahs_data:
    yuk_low[k] = np.array([np.exp(interp[k](np.log(m))) for m in mu_low])

# ========================================================
# Combine into full arrays (M_Z to M_Planck)
# ========================================================
mu_full = np.concatenate([mu_low, mu_high])
yuk_full = {}
key_order = ['yu','yc','yt','yd','ys','yb','ye','ymu','ytau']
sol_idx = {k: 3+i for i, k in enumerate(key_order)}

for k in key_order:
    yuk_full[k] = np.concatenate([yuk_low[k], sol_high.y[sol_idx[k]]])

# Also gauge couplings (1-loop for full range for panel 4)
sol_full_g = solve_ivp(sm_rge, (0, t_end_high),
    [g1_MZ, g2_MZ, g3_MZ] + [ahs_data[k][0] for k in key_order],
    t_eval=np.linspace(0, t_end_high, 3000),
    method='RK45', rtol=1e-10, atol=1e-12)
mu_gauge = MZ * np.exp(sol_full_g.t)
g1_arr, g2_arr, g3_arr = sol_full_g.y[0], sol_full_g.y[1], sol_full_g.y[2]

# ========================================================
# Koide functions
# ========================================================
def koide(m1, m2, m3):
    s = m1 + m2 + m3
    sq = np.sqrt(m1) + np.sqrt(m2) + np.sqrt(m3)
    return s / sq**2

def koide_inv(m1, m2, m3):
    return koide(1/m1, 1/m2, 1/m3)

def koide_signed(m1, m2, m3, s1, s2, s3):
    s = m1 + m2 + m3
    sq = s1*np.sqrt(m1) + s2*np.sqrt(m2) + s3*np.sqrt(m3)
    return s / sq**2

def z_ratio(K):
    return 3*K - 1

# ========================================================
# Compute Koide ratios
# ========================================================
n = len(mu_full)
yu, yc, yt = yuk_full['yu'], yuk_full['yc'], yuk_full['yt']
yd, ys, yb = yuk_full['yd'], yuk_full['ys'], yuk_full['yb']
ye, ymu, ytau = yuk_full['ye'], yuk_full['ymu'], yuk_full['ytau']

# Leptons (standard)
zr_lep = np.array([z_ratio(koide(ye[i], ymu[i], ytau[i])) for i in range(n)])

# Down quarks (inverse)
zr_inv_d = np.array([z_ratio(koide_inv(yd[i], ys[i], yb[i])) for i in range(n)])

# (t,b,c) standard
zr_tbc = np.array([z_ratio(koide(yt[i], yb[i], yc[i])) for i in range(n)])

# (b,c,s) with signs (+,+,-)
zr_bcs_signed = np.array([z_ratio(koide_signed(yb[i], yc[i], ys[i], 1, 1, -1))
                           for i in range(n)])

# (b,c,s) standard
zr_bcs = np.array([z_ratio(koide(yb[i], yc[i], ys[i])) for i in range(n)])

# (c,s,d) with signs (+,+,-)
zr_csd_signed = np.array([z_ratio(koide_signed(yc[i], ys[i], yd[i], 1, 1, -1))
                           for i in range(n)])

# (1/s, 1/c, 1/t) with signs (+,+,-)
zr_inv_sct = np.array([z_ratio(koide_signed(1/ys[i], 1/yc[i], 1/yt[i], 1, 1, -1))
                        for i in range(n)])

# ========================================================
# Find crossings of z_ratio = 1 (K = 2/3)
# ========================================================
print("=" * 80)
print("CROSSINGS OF ⟨z²⟩/z₀² = 1 (K = 2/3)")
print("=" * 80)

for name, zr in [("K(e,μ,τ)", zr_lep),
                  ("K⁻¹(d,s,b)", zr_inv_d),
                  ("K(t,b,c)", zr_tbc),
                  ("K(b,c,s) (+,+,-)", zr_bcs_signed),
                  ("K(1/s,1/c,1/t) (+,+,-)", zr_inv_sct)]:
    crossings = []
    for i in range(n-1):
        if (zr[i] - 1) * (zr[i+1] - 1) < 0:
            frac = (1 - zr[i]) / (zr[i+1] - zr[i])
            mu_cross = mu_full[i] * (mu_full[i+1]/mu_full[i])**frac
            crossings.append(mu_cross)
    if crossings:
        for mc in crossings:
            print(f"  {name:30s}: crosses 1 at μ = {mc:.2e} GeV")
    else:
        # Find closest approach
        idx = np.argmin(np.abs(zr - 1))
        print(f"  {name:30s}: no crossing. Closest: zr={zr[idx]:.6f} at μ={mu_full[idx]:.2e} GeV  "
              f"(δ = {(zr[idx]-1)*100:+.3f}%)")

# ========================================================
# Print values at key scales
# ========================================================
print("\n" + "=" * 80)
print("⟨z²⟩/z₀² = 3K - 1 at key scales (= 1 is exact Koide)")
print("=" * 80)

for target_mu, name in [(MZ, 'M_Z'), (1e3, '1 TeV'), (1e4, '10 TeV'),
                          (1e7, '10^7'), (2e16, 'M_GUT'), (2.4e18, 'M_Pl')]:
    idx = np.argmin(np.abs(mu_full - target_mu))
    K_lep = koide(ye[idx], ymu[idx], ytau[idx])
    K_inv = koide_inv(yd[idx], ys[idx], yb[idx])
    K_tbc = koide(yt[idx], yb[idx], yc[idx])
    K_bcs_s = koide_signed(yb[idx], yc[idx], ys[idx], 1, 1, -1)
    K_inv_sct = koide_signed(1/ys[idx], 1/yc[idx], 1/yt[idx], 1, 1, -1)
    pct = lambda K: (K - 2/3)/(2/3)*100
    print(f"\nμ = {name} ({mu_full[idx]:.2e} GeV):")
    print(f"  K(e,μ,τ)              = {K_lep:.8f}  zr = {3*K_lep-1:.6f}  δ = {pct(K_lep):+.4f}%")
    print(f"  K⁻¹(d,s,b)            = {K_inv:.8f}  zr = {3*K_inv-1:.6f}  δ = {pct(K_inv):+.4f}%")
    print(f"  K(t,b,c)              = {K_tbc:.8f}  zr = {3*K_tbc-1:.6f}  δ = {pct(K_tbc):+.4f}%")
    print(f"  K(b,c,s) (+,+,-)      = {K_bcs_s:.8f}  zr = {3*K_bcs_s-1:.6f}  δ = {pct(K_bcs_s):+.4f}%")
    print(f"  K(1/s,1/c,1/t) (+,+,-) = {K_inv_sct:.8f}  zr = {3*K_inv_sct-1:.6f}  δ = {pct(K_inv_sct):+.4f}%")

# ========================================================
# PLOT
# ========================================================
fig, axes = plt.subplots(2, 2, figsize=(14, 11))

# --- Panel 1: Primary tuples ---
ax = axes[0, 0]
ax.semilogx(mu_full, zr_lep, 'b-', linewidth=2.0, label=r'$K(e,\mu,\tau)$')
ax.semilogx(mu_full, zr_inv_d, 'r-', linewidth=2.0, label=r'$K^{-1}(d,s,b)$')
ax.axhline(1.0, color='gray', linestyle='--', alpha=0.7, linewidth=1.5,
           label=r'$\langle z_i^2\rangle = z_0^2$')

# Mark AHS data points
for k, (yf, col) in enumerate([('inv_d', 'r'), ('lep', 'b')]):
    for ii, ms in enumerate(ahs_mu):
        idx_a = np.argmin(np.abs(mu_full - ms))
        if k == 0:
            ax.plot(ms, zr_inv_d[idx_a], 'o', color=col, markersize=6, zorder=5)
        else:
            ax.plot(ms, zr_lep[idx_a], 'o', color=col, markersize=6, zorder=5)

# Vertical lines
ax.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax.text(1.3e7, 0.961, r'AHS $\rightarrow$ 1-loop', fontsize=8, color='green')
for s, lbl in [(1e3, '1 TeV'), (2e16, r'$M_{\rm GUT}$')]:
    ax.axvline(s, color='green', linestyle=':', alpha=0.3)
    ax.text(s*1.3, 1.007, lbl, fontsize=8, color='green')

ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'$\langle z_i^2\rangle / z_0^2$', fontsize=12)
ax.set_title('Primary Koide tuples (AHS + 1-loop)', fontsize=13)
ax.legend(fontsize=10, loc='lower left')
ax.set_xlim(MZ, M_Planck)
ax.set_ylim(0.955, 1.015)

# --- Panel 2: Chain tuples ---
ax = axes[0, 1]
ax.semilogx(mu_full, zr_bcs_signed, 'darkorange', linewidth=2,
            label=r'$K(b,c,s)$ signs $(+,+,-)$')
ax.semilogx(mu_full, zr_tbc, 'purple', linewidth=2, label=r'$K(t,b,c)$')
ax.semilogx(mu_full, zr_inv_sct, 'teal', linewidth=2, linestyle='--',
            label=r'$K(1/s,1/c,1/t)$ signs $(+,+,-)$')
ax.axhline(1.0, color='gray', linestyle='--', alpha=0.7, linewidth=1.5)
ax.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'$\langle z_i^2\rangle / z_0^2$', fontsize=12)
ax.set_title('Chain Koide tuples (signed roots)', fontsize=13)
ax.legend(fontsize=9, loc='best')
ax.set_xlim(MZ, M_Planck)

# --- Panel 3: Zoom on primary (deviations) ---
ax = axes[1, 0]
ax.semilogx(mu_full, (zr_lep - 1)*1e4, 'b-', linewidth=2,
            label=r'$K(e,\mu,\tau)$ [$\times 10^{-4}$]')
ax.semilogx(mu_full, (zr_inv_d - 1)*1e2, 'r-', linewidth=2,
            label=r'$K^{-1}(d,s,b)$ [$\times 10^{-2}$]')
ax.axhline(0, color='gray', linestyle='--', alpha=0.7)
ax.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'deviation from Koide', fontsize=12)
ax.set_title(r'$\langle z_i^2\rangle/z_0^2 - 1$ (different multipliers)', fontsize=13)
ax.legend(fontsize=10)
ax.set_xlim(MZ, M_Planck)
ax.text(5e14, -1.0, r'leptons: $\times 10^{-4}$', color='blue', fontsize=9)
ax.text(5e14, -2.0, r'down quarks: $\times 10^{-2}$', color='red', fontsize=9)

# --- Panel 4: Gauge couplings ---
ax = axes[1, 1]
alpha1 = g1_arr**2 / (4*np.pi)
alpha2 = g2_arr**2 / (4*np.pi)
alpha3 = g3_arr**2 / (4*np.pi)
ax.semilogx(mu_gauge, 1/alpha1, 'b-', linewidth=1.5, label=r'$\alpha_1^{-1}$')
ax.semilogx(mu_gauge, 1/alpha2, 'r-', linewidth=1.5, label=r'$\alpha_2^{-1}$')
ax.semilogx(mu_gauge, 1/alpha3, 'g-', linewidth=1.5, label=r'$\alpha_3^{-1}$')
ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'$\alpha_i^{-1}$', fontsize=12)
ax.set_title('Gauge coupling running (1-loop SM)', fontsize=13)
ax.legend(fontsize=10)
ax.set_xlim(MZ, M_Planck)

plt.tight_layout()
plt.savefig('figures/rg_ahs_to_planck.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/rg_ahs_to_planck.png', dpi=150, bbox_inches='tight')
print("\nSaved figures/rg_ahs_to_planck.{pdf,png}")

# ========================================================
# SUMMARY FIGURE: just zr for the paper
# ========================================================
fig2, ax2 = plt.subplots(1, 1, figsize=(8, 5.5))

ax2.semilogx(mu_full, zr_lep, 'b-', linewidth=2.2,
             label=r'$K(e,\mu,\tau)$')
ax2.semilogx(mu_full, zr_inv_d, 'r-', linewidth=2.2,
             label=r'$K^{-1}(d,s,b)$')
ax2.semilogx(mu_full, zr_bcs_signed, 'darkorange', linewidth=1.8,
             label=r'$K(b,c,s)_{(+,+,-)}$')
ax2.semilogx(mu_full, zr_tbc, 'purple', linewidth=1.8,
             label=r'$K(t,b,c)$')

ax2.axhline(1.0, color='gray', linestyle='--', alpha=0.7, linewidth=1.5,
            label=r'Koide: $\langle z_i^2\rangle = z_0^2$')

# Mark AHS anchor points on inv_d
for ms in ahs_mu:
    idx_a = np.argmin(np.abs(mu_full - ms))
    ax2.plot(ms, zr_inv_d[idx_a], 'ro', markersize=5, zorder=5)

# Transition line
ax2.axvline(1e7, color='green', linestyle=':', alpha=0.4, linewidth=1)
ax2.text(1.5e7, 0.963, r'AHS$\to$1-loop', fontsize=8, color='green', rotation=90)

# Scale labels
for s, lbl in [(173, r'$m_t$'), (1e3, '1 TeV'), (2e16, r'$M_{\rm GUT}$')]:
    ax2.axvline(s, color='gray', linestyle=':', alpha=0.2)

ax2.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax2.set_ylabel(r'$\langle z_i^2\rangle / z_0^2 = 3K - 1$', fontsize=13)
ax2.set_title('Koide ratios under RG flow (AHS multi-loop + SM 1-loop)', fontsize=13)
ax2.legend(fontsize=10, loc='best')
ax2.set_xlim(MZ, M_Planck)
ax2.set_ylim(0.93, 1.25)

plt.tight_layout()
plt.savefig('figures/rg_koide_summary.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/rg_koide_summary.png', dpi=150, bbox_inches='tight')
print("Saved figures/rg_koide_summary.{pdf,png}")
