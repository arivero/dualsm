#!/usr/bin/env python3
"""
plot_panels.py — Publication panels for the Koide RG note.

Panel A: Non-exotic tuples (ρ vs μ)
Panel B: Exotic tuples (ρ vs μ)
Panel C: Histogram of |δ| for all tuples at 1 TeV

Below 10^7 GeV: AHS discrete data points (markers + straight lines).
Above 10^7 GeV: 1-loop SM RGE from AHS boundary values.
"""
import numpy as np
from scipy.integrate import solve_ivp
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# === AHS data at 4 scales ===
MZ = 91.1876
ahs_mu = np.array([91.1876, 1e3, 1e4, 1e7])
ahs_data = {
    'yu': np.array([7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6]),
    'yc': np.array([3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3]),
    'yt': np.array([0.967,   0.788,   0.646,   0.445]),
    'yd': np.array([1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5]),
    'ys': np.array([3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4]),
    'yb': np.array([1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2]),
    'ye': np.array([2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6]),
    'ymu': np.array([5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4]),
    'ytau': np.array([0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2]),
}

# 1-loop SM RGEs (for extrapolation above 10^7 only)
b_SM = np.array([41.0/10, -19.0/6, -7.0])
g1_MZ = np.sqrt(4*np.pi*0.01017*5/3)
g2_MZ = np.sqrt(4*np.pi*0.03378)
g3_MZ = np.sqrt(4*np.pi*0.1181)

def sm_rge(t, y):
    g1,g2,g3 = y[0],y[1],y[2]
    yu,yc,yt = y[3],y[4],y[5]
    yd,ys,yb = y[6],y[7],y[8]
    ye,ymu,ytau = y[9],y[10],y[11]
    fac = 1.0/(16*np.pi**2)
    dg1 = fac*b_SM[0]*g1**3
    dg2 = fac*b_SM[1]*g2**3
    dg3 = fac*b_SM[2]*g3**3
    T = 3*(yu**2+yc**2+yt**2+yd**2+ys**2+yb**2)+ye**2+ymu**2+ytau**2
    G_u = 17./20*g1**2+9./4*g2**2+8.*g3**2
    G_d = 1./4*g1**2+9./4*g2**2+8.*g3**2
    G_e = 9./4*g1**2+9./4*g2**2
    dyu = fac*yu*(1.5*yu**2+1.5*yd**2-G_u+T)
    dyc = fac*yc*(1.5*yc**2+1.5*ys**2-G_u+T)
    dyt = fac*yt*(1.5*yt**2+1.5*yb**2-G_u+T)
    dyd = fac*yd*(1.5*yd**2+1.5*yu**2-G_d+T)
    dys = fac*ys*(1.5*ys**2+1.5*yc**2-G_d+T)
    dyb = fac*yb*(1.5*yb**2+1.5*yt**2-G_d+T)
    dye = fac*ye*(1.5*ye**2-G_e+T)
    dymu = fac*ymu*(1.5*ymu**2-G_e+T)
    dytau = fac*ytau*(1.5*ytau**2-G_e+T)
    return [dg1,dg2,dg3,dyu,dyc,dyt,dyd,dys,dyb,dye,dymu,dytau]

M_Pl = 2.4e18
t_match = np.log(1e7/MZ)
t_end = np.log(M_Pl/MZ)
key_order = ['yu','yc','yt','yd','ys','yb','ye','ymu','ytau']

# Run gauge couplings from M_Z to 10^7 (needed for boundary)
sol_g = solve_ivp(sm_rge, (0, t_match),
    [g1_MZ,g2_MZ,g3_MZ]+[ahs_data[k][0] for k in key_order],
    method='RK45', rtol=1e-10, atol=1e-12)
g_at_10_7 = [sol_g.y[i,-1] for i in range(3)]

# Run 1-loop from 10^7 to Planck
y0_high = g_at_10_7 + [ahs_data[k][-1] for k in key_order]
t_eval_high = np.linspace(t_match, t_end, 2000)
sol_high = solve_ivp(sm_rge, (t_match, t_end), y0_high,
    t_eval=t_eval_high, method='RK45', rtol=1e-10, atol=1e-12)
mu_high = MZ*np.exp(sol_high.t)

# Extract high-energy Yukawas
sol_idx = {k: 3+i for i,k in enumerate(key_order)}
yuk_high = {k: sol_high.y[sol_idx[k]] for k in key_order}

# Koide functions
def koide(m1,m2,m3):
    return (m1+m2+m3)/(np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2
def koide_inv(m1,m2,m3):
    return koide(1/m1,1/m2,1/m3)
def koide_s(m1,m2,m3,s1,s2,s3):
    return (m1+m2+m3)/(s1*np.sqrt(m1)+s2*np.sqrt(m2)+s3*np.sqrt(m3))**2
def rho(K): return 3*K-1

# Compute ρ at AHS points (discrete)
def rho_at_ahs(func, *keys_and_args):
    """Compute ρ at 4 AHS scales."""
    return np.array([func(i) for i in range(4)])

n_high = len(mu_high)

# AHS discrete ρ values
rho_lep_ahs = np.array([rho(koide(ahs_data['ye'][i], ahs_data['ymu'][i], ahs_data['ytau'][i])) for i in range(4)])
rho_inv_d_ahs = np.array([rho(koide_inv(ahs_data['yd'][i], ahs_data['ys'][i], ahs_data['yb'][i])) for i in range(4)])
rho_inv_chain_ahs = np.array([rho(koide_s(1/ahs_data['ys'][i], 1/ahs_data['yc'][i], 1/ahs_data['yt'][i], 1,1,-1)) for i in range(4)])
rho_tbt_ahs = np.array([rho(koide(ahs_data['yt'][i], ahs_data['yb'][i], ahs_data['ytau'][i])) for i in range(4)])
rho_t_inv_cs_ahs = np.array([rho(koide_s(ahs_data['yt'][i], 1/ahs_data['yc'][i], 1/ahs_data['ys'][i], 1,-1,-1)) for i in range(4)])
rho_u_mu_tau_ahs = np.array([rho(koide(ahs_data['yu'][i], ahs_data['ymu'][i], ahs_data['ytau'][i])) for i in range(4)])
rho_inv_dst_ahs = np.array([rho(koide_inv(ahs_data['yd'][i], ahs_data['ys'][i], ahs_data['ytau'][i])) for i in range(4)])

# High-energy ρ curves (1-loop RGE, above 10^7)
rho_lep_hi = np.array([rho(koide(yuk_high['ye'][i], yuk_high['ymu'][i], yuk_high['ytau'][i])) for i in range(n_high)])
rho_inv_d_hi = np.array([rho(koide_inv(yuk_high['yd'][i], yuk_high['ys'][i], yuk_high['yb'][i])) for i in range(n_high)])
rho_inv_chain_hi = np.array([rho(koide_s(1/yuk_high['ys'][i], 1/yuk_high['yc'][i], 1/yuk_high['yt'][i], 1,1,-1)) for i in range(n_high)])
rho_tbt_hi = np.array([rho(koide(yuk_high['yt'][i], yuk_high['yb'][i], yuk_high['ytau'][i])) for i in range(n_high)])
rho_t_inv_cs_hi = np.array([rho(koide_s(yuk_high['yt'][i], 1/yuk_high['yc'][i], 1/yuk_high['ys'][i], 1,-1,-1)) for i in range(n_high)])
rho_u_mu_tau_hi = np.array([rho(koide(yuk_high['yu'][i], yuk_high['ymu'][i], yuk_high['ytau'][i])) for i in range(n_high)])
rho_inv_dst_hi = np.array([rho(koide_inv(yuk_high['yd'][i], yuk_high['ys'][i], yuk_high['ytau'][i])) for i in range(n_high)])

# ================================================================
# FIGURE: 3-panel (A, B, C-histogram)
# ================================================================
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# --- Panel A: Non-exotic ---
ax = axes[0]
# AHS points + straight lines (honest discrete data)
ax.semilogx(ahs_mu, rho_lep_ahs, 'o-', color='#2166ac', linewidth=2, markersize=6,
            label=r'$K(e,\mu,\tau)$')
ax.semilogx(ahs_mu, rho_inv_d_ahs, 's-', color='#d73027', linewidth=2, markersize=6,
            label=r'$K^{-1}(d,s,b)$')
ax.semilogx(ahs_mu, rho_inv_chain_ahs, '^-', color='#f46d43', linewidth=1.5, markersize=5,
            label=r'$K(1/s,1/c,1/t)_{(+,+,-)}$')
# 1-loop extrapolation above 10^7
ax.semilogx(mu_high, rho_lep_hi, color='#2166ac', linewidth=1.5, linestyle='--', alpha=0.7)
ax.semilogx(mu_high, rho_inv_d_hi, color='#d73027', linewidth=1.5, linestyle='--', alpha=0.7)
ax.semilogx(mu_high, rho_inv_chain_hi, color='#f46d43', linewidth=1.2, linestyle='--', alpha=0.7)

ax.axhline(1.0, color='black', linewidth=1, alpha=0.5)
ax.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax.text(1.5e7, 0.992, r'AHS$\to$1-loop', fontsize=7, color='green', rotation=90)
ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'$\rho = \langle z_i^2\rangle/z_0^2$', fontsize=12)
ax.set_title('(a) Non-exotic Koide tuples', fontsize=13)
ax.legend(fontsize=9, loc='lower left')
ax.set_xlim(MZ, M_Pl)
ax.set_ylim(0.988, 1.008)
ax.text(200, 1.006, r'$\rho = 1$: exact Koide', fontsize=8, color='gray')

# --- Panel B: Next-best pure-sector tuples ---
ax = axes[1]
# Redraw panel A tuples for context (thin)
ax.semilogx(ahs_mu, rho_lep_ahs, 'o-', color='#2166ac', linewidth=1, markersize=4, alpha=0.3)
ax.semilogx(ahs_mu, rho_inv_d_ahs, 's-', color='#d73027', linewidth=1, markersize=4, alpha=0.3)
ax.semilogx(mu_high, rho_lep_hi, color='#2166ac', linewidth=0.8, linestyle='--', alpha=0.2)
ax.semilogx(mu_high, rho_inv_d_hi, color='#d73027', linewidth=0.8, linestyle='--', alpha=0.2)
# Chain tuple
ax.semilogx(ahs_mu, rho_inv_chain_ahs, '^-', color='#f46d43', linewidth=2, markersize=5,
            label=r'$K(1/s,1/c,1/t)_{(+,+,-)}$')
ax.semilogx(mu_high, rho_inv_chain_hi, color='#f46d43', linewidth=1.5, linestyle='--', alpha=0.7)
# Next-best quark tuples from AHS data
rho_ucs_ahs = np.array([rho(koide_s(ahs_data['yu'][i], ahs_data['yc'][i], ahs_data['ys'][i], 1,-1,-1)) for i in range(4)])
rho_csb_ahs = np.array([rho(koide_s(ahs_data['yc'][i], ahs_data['ys'][i], ahs_data['yb'][i], 1,-1,1)) for i in range(4)])
ax.semilogx(ahs_mu, rho_ucs_ahs, 'D-', color='#018571', linewidth=1.5, markersize=5,
            label=r'$K(u,c,s)_{(+,-,-)}$')
ax.semilogx(ahs_mu, rho_csb_ahs, 'v-', color='#d8b365', linewidth=1.5, markersize=5,
            label=r'$K(c,s,b)_{(+,-,+)}$')

ax.axhline(1.0, color='black', linewidth=1, alpha=0.5)
ax.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax.set_xlabel(r'$\mu$ [GeV]', fontsize=12)
ax.set_ylabel(r'$\rho$', fontsize=12)
ax.set_title('(b) Next-best pure-sector tuples', fontsize=13)
ax.legend(fontsize=9, loc='best')
ax.set_xlim(MZ, M_Pl)
ax.set_ylim(0.93, 1.08)

# --- Panel C: Histogram of best |delta| (pure-sector only) ---
particles = {
    'u': ahs_data['yu'], 'c': ahs_data['yc'], 't': ahs_data['yt'],
    'd': ahs_data['yd'], 's': ahs_data['ys'], 'b': ahs_data['yb'],
    'e': ahs_data['ye'], 'μ': ahs_data['ymu'], 'τ': ahs_data['ytau'],
}
_quarks = {'u','c','t','d','s','b','u+d','0'}
_leptons = {'e','μ','τ'}

all_entries_c = [(name, vals) for name, vals in particles.items()]
for name, vals in list(particles.items()):
    all_entries_c.append(('1/'+name, 1.0/vals))
all_entries_c.append(('u+d', ahs_data['yu']+ahs_data['yd']))
all_entries_c.append(('0', np.zeros(4)))

sign_patterns_c = [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)]

def has_mixed_direct_inverse(n1, n2, n3):
    inv = [nm.startswith('1/') for nm in [n1, n2, n3]]
    if any(inv) and not all(inv): return True
    bases = [nm.replace('1/','') for nm in [n1, n2, n3]]
    return len(bases) != len(set(bases))

def is_mixed_ql(n1, n2, n3):
    base = {n.replace('1/','') for n in [n1, n2, n3]}
    return bool(base & _quarks) and bool(base & _leptons)

best_dir = []
best_inv = []
skipped = 0
scale_idx = 1  # 1 TeV
for (n1,v1),(n2,v2),(n3,v3) in combinations(all_entries_c, 3):
    if has_mixed_direct_inverse(n1, n2, n3):
        skipped += 1; continue
    if is_mixed_ql(n1, n2, n3):
        continue  # exclude mixed q+l from main
    is_inv = all(nm.startswith('1/') for nm in [n1, n2, n3])
    for s1,s2,s3 in sign_patterns_c:
        if n1=='0' and s1==-1: continue
        if n2=='0' and s2==-1: continue
        if n3=='0' and s3==-1: continue
        m = [v1[scale_idx], v2[scale_idx], v3[scale_idx]]
        if any(np.isinf(x) for x in m): continue
        den = (s1*np.sqrt(abs(m[0]))+s2*np.sqrt(abs(m[1]))+s3*np.sqrt(abs(m[2])))**2
        if den < 1e-30: continue
        K = sum(m)/den
        delta_pct = abs(K - 2/3)/(2/3)*100
        if is_inv:
            best_inv.append(delta_pct)
        else:
            best_dir.append(delta_pct)

print(f"Panel C: {len(best_dir)+len(best_inv)} pure-sector tuples at 1 TeV (skipped {skipped} d/i mixed)")

ax = axes[2]
bins_c = np.logspace(-4, 3, 80)
ax.hist(best_dir, bins=bins_c, color='#2166ac', edgecolor='white',
        alpha=0.5, linewidth=0.3, label=f'Direct [{len(best_dir)}]')
ax.hist(best_inv, bins=bins_c, color='#d73027', edgecolor='white',
        alpha=0.5, linewidth=0.3, label=f'Inverse [{len(best_inv)}]')
ax.set_xscale('log')
ax.axvline(0.0003, color='#d73027', linewidth=2.5, linestyle='-',
           label=r"K$^{-1}$(d,s,b) $\delta$=0.0003%", zorder=10)
ax.axvline(0.17, color='#2166ac', linewidth=2.5, linestyle='-',
           label=r"K(e,$\mu$,$\tau$) $\delta$=0.17%", zorder=10)
ax.axvline(0.046, color='#f46d43', linewidth=1.5, linestyle='--',
           label=r"K(1/s,1/c,1/t) $\delta$=0.046%", zorder=10)
ax.set_xlabel(r'$|\delta|$ (%) at 1 TeV', fontsize=11)
ax.set_ylabel('Number of tuples', fontsize=11)
ax.set_title('(c) Koide deviations at 1 TeV', fontsize=13)
ax.legend(fontsize=8, loc='upper left')

plt.tight_layout()
plt.savefig('figures/panels_abc.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/panels_abc.png', dpi=150, bbox_inches='tight')
print("Saved figures/panels_abc.{pdf,png}")

# ================================================================
# FIGURE: Summary (single panel, for the main paper)
# ================================================================
fig2, ax2 = plt.subplots(1, 1, figsize=(9, 6))

# AHS discrete points
ax2.semilogx(ahs_mu, rho_lep_ahs, 'o-', color='#2166ac', linewidth=2.5, markersize=7,
             label=r'$K(e,\mu,\tau)$: $\delta = 0.17\%$')
ax2.semilogx(ahs_mu, rho_inv_d_ahs, 's-', color='#d73027', linewidth=2.5, markersize=7,
             label=r'$K^{-1}(d,s,b)$: crosses $\rho=1$ at 1 TeV')
ax2.semilogx(ahs_mu, rho_inv_chain_ahs, '^-', color='#f46d43', linewidth=1.8, markersize=6,
             label=r'$K(1/s,1/c,1/t)_{(+,+,-)}$')
ax2.semilogx(ahs_mu, rho_tbt_ahs, 'D-', color='#7b3294', linewidth=1.5, markersize=5,
             label=r'$K(t,b,\tau)$')
# 1-loop extrapolation above 10^7
ax2.semilogx(mu_high, rho_lep_hi, color='#2166ac', linewidth=1.5, linestyle='--', alpha=0.6)
ax2.semilogx(mu_high, rho_inv_d_hi, color='#d73027', linewidth=1.5, linestyle='--', alpha=0.6)
ax2.semilogx(mu_high, rho_inv_chain_hi, color='#f46d43', linewidth=1.2, linestyle='--', alpha=0.6)
ax2.semilogx(mu_high, rho_tbt_hi, color='#7b3294', linewidth=1.0, linestyle='--', alpha=0.6)

ax2.axhline(1.0, color='black', linewidth=1, alpha=0.4)
ax2.fill_between([MZ, M_Pl], 0.998, 1.002, color='gold', alpha=0.15,
                 label=r'$|\rho-1| < 0.2\%$')

ax2.axvline(1e7, color='green', linestyle=':', alpha=0.3)
ax2.text(1.5e7, 0.96, r'AHS$\to$1-loop', fontsize=8, color='green', rotation=90)

for s, lbl in [(1e3, '1 TeV'), (2e16, r'$M_{\rm GUT}$')]:
    ax2.axvline(s, color='gray', linestyle=':', alpha=0.2)
    ax2.text(s*1.2, 1.045, lbl, fontsize=8, color='gray')

ax2.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax2.set_ylabel(r'$\rho = \langle z_i^2\rangle / z_0^2 = 3K - 1$', fontsize=13)
ax2.set_title(r'Charge-lattice ratio $\rho$ under RG flow (AHS + SM 1-loop)', fontsize=14)
ax2.legend(fontsize=9, loc='upper left')
ax2.set_xlim(MZ, M_Pl)
ax2.set_ylim(0.955, 1.055)

plt.tight_layout()
plt.savefig('figures/rho_summary.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/rho_summary.png', dpi=150, bbox_inches='tight')
print("Saved figures/rho_summary.{pdf,png}")
