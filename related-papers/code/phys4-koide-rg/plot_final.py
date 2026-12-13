#!/usr/bin/env python3
"""
plot_final.py — Final publication plots.

Uses PyR@TE 2-loop data (M_Z to M_Planck).
Plots ρ = ⟨z²⟩/z₀² = 3K - 1 directly (no subtraction, no abs).
Density plot of ALL tuples at full RG range.
Top-20 table at 10 TeV.
"""
import numpy as np
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Load PyR@TE data (M_Z to M_Planck)
data = np.load('data/pyrate_sm_2loop.npz')
mu_pyrate = data['mu']
yu_p, yc_p, yt_p = data['yu'], data['yc'], data['yt']
yd_p, ys_p, yb_p = data['yd'], data['ys'], data['yb']
ye_p, ymu_p, ytau_p = data['ye'], data['ymu'], data['ytau']

# --- 1-loop backward extrapolation from M_Z down to 10 GeV ---
from scipy.integrate import solve_ivp

MZ = 91.1876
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

key_order = ['yu','yc','yt','yd','ys','yb','ye','ymu','ytau']
y0_MZ = [g1_MZ, g2_MZ, g3_MZ,
         yu_p[0], yc_p[0], yt_p[0], yd_p[0], ys_p[0], yb_p[0],
         ye_p[0], ymu_p[0], ytau_p[0]]

t_low = np.log(10.0/MZ)  # negative
t_eval_low = np.linspace(0, t_low, 200)  # 0 to negative
sol_low = solve_ivp(sm_rge, (0, t_low), y0_MZ,
    t_eval=t_eval_low, method='RK45', rtol=1e-10, atol=1e-12)
mu_low = MZ * np.exp(sol_low.t)

# Combine: low (reversed to go 10→M_Z) + PyR@TE (M_Z→Planck)
# sol_low.t goes 0→negative, so mu_low goes M_Z→10. Reverse to get 10→M_Z.
mu_low_rev = mu_low[::-1]
# Skip the first PyR@TE point (M_Z) to avoid duplicate
mu = np.concatenate([mu_low_rev[:-1], mu_pyrate])

sol_yuk = {k: sol_low.y[3+i][::-1] for i, k in enumerate(key_order)}
yu = np.concatenate([sol_yuk['yu'][:-1], yu_p])
yc = np.concatenate([sol_yuk['yc'][:-1], yc_p])
yt = np.concatenate([sol_yuk['yt'][:-1], yt_p])
yd = np.concatenate([sol_yuk['yd'][:-1], yd_p])
ys = np.concatenate([sol_yuk['ys'][:-1], ys_p])
yb = np.concatenate([sol_yuk['yb'][:-1], yb_p])
ye = np.concatenate([sol_yuk['ye'][:-1], ye_p])
ymu = np.concatenate([sol_yuk['ymu'][:-1], ymu_p])
ytau = np.concatenate([sol_yuk['ytau'][:-1], ytau_p])
n = len(mu)
print(f"Extended range: {mu[0]:.1f} to {mu[-1]:.2e} GeV ({n} points)")

# Koide functions
def koide(m1,m2,m3):
    return (m1+m2+m3)/(np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2
def koide_inv(m1,m2,m3):
    return koide(1/m1,1/m2,1/m3)
def koide_s(m1,m2,m3,s1,s2,s3):
    d = (s1*np.sqrt(m1)+s2*np.sqrt(m2)+s3*np.sqrt(m3))**2
    if d < 1e-30: return np.inf
    return (m1+m2+m3)/d
def rho(K): return 3*K-1

# Named tuples with full RG arrays
named = {}
named['K(e,μ,τ)'] = np.array([rho(koide(ye[i],ymu[i],ytau[i])) for i in range(n)])
named['K⁻¹(d,s,b)'] = np.array([rho(koide_inv(yd[i],ys[i],yb[i])) for i in range(n)])
named['K(1/s,1/c,1/t)₊₊₋'] = np.array([rho(koide_s(1/ys[i],1/yc[i],1/yt[i],1,1,-1)) for i in range(n)])
named['K(t,b,τ)'] = np.array([rho(koide(yt[i],yb[i],ytau[i])) for i in range(n)])
named['K(t,1/c,1/s)₊₋₋'] = np.array([rho(koide_s(yt[i],1/yc[i],1/ys[i],1,-1,-1)) for i in range(n)])
named['K(u,μ,τ)'] = np.array([rho(koide(yu[i],ymu[i],ytau[i])) for i in range(n)])
named['K⁻¹(d,s,τ)'] = np.array([rho(koide_inv(yd[i],ys[i],ytau[i])) for i in range(n)])
named['K(t,b,c)'] = np.array([rho(koide(yt[i],yb[i],yc[i])) for i in range(n)])
named['K(b,c,s)₊₊₋'] = np.array([rho(koide_s(yb[i],yc[i],ys[i],1,1,-1)) for i in range(n)])

# ================================================================
# Build ALL tuples for density plot
# ================================================================
particles = {
    'u': yu, 'c': yc, 't': yt,
    'd': yd, 's': ys, 'b': yb,
    'e': ye, 'μ': ymu, 'τ': ytau,
}
all_entries = [(name, vals) for name, vals in particles.items()]
# Add inverses
for name, vals in list(particles.items()):
    all_entries.append(('1/'+name, 1.0/vals))

quarks = {'u','c','t','d','s','b'}
leptons = {'e','μ','τ'}

sign_patterns = [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)]

def categorize(n1,n2,n3):
    base = {n.replace('1/','') for n in [n1,n2,n3]}
    has_q = bool(base & quarks)
    has_l = bool(base & leptons)
    if has_q and has_l: return 'mixed'
    elif has_l: return 'lepton'
    else: return 'quark'

def has_mixed_direct_inverse(n1, n2, n3):
    """Reject tuples that mix direct masses and inverse masses."""
    inv = [nm.startswith('1/') for nm in [n1, n2, n3]]
    if any(inv) and not all(inv):
        return True
    bases = [nm.replace('1/','') for nm in [n1, n2, n3]]
    return len(bases) != len(set(bases))

all_tuples = []  # (name, cat, rho_array)
print("Computing all tuples along RG flow...")
count = 0
skipped = 0
for (n1,v1),(n2,v2),(n3,v3) in combinations(all_entries, 3):
    if has_mixed_direct_inverse(n1,n2,n3):
        skipped += 1
        continue
    cat = categorize(n1,n2,n3)
    for signs in sign_patterns:
        s1,s2,s3 = signs
        rhos = np.zeros(n)
        valid = True
        for i in range(n):
            m = [v1[i],v2[i],v3[i]]
            if any(np.isinf(x) or x <= 0 for x in m):
                valid = False; break
            K = koide_s(m[0],m[1],m[2],s1,s2,s3)
            if np.isinf(K) or np.isnan(K):
                valid = False; break
            rhos[i] = rho(K)
        if not valid: continue
        sign_str = f"({'+' if s1>0 else '-'},{'+' if s2>0 else '-'},{'+' if s3>0 else '-'})"
        name = f"K({n1},{n2},{n3}) {sign_str}"
        all_tuples.append((name, cat, rhos))
        count += 1
        if count % 500 == 0:
            print(f"  {count} tuples...")

print(f"Total: {count} tuples (skipped {skipped} with duplicate particles)")

# ================================================================
# Top 20 at 10 TeV
# ================================================================
idx_10t = np.argmin(np.abs(mu - 1e4))
print(f"\n{'='*80}")
print(f"TOP 20 TUPLES AT μ = 10 TeV ({mu[idx_10t]:.0f} GeV)")
print(f"{'='*80}")
ranked = sorted(all_tuples, key=lambda x: abs(x[2][idx_10t] - 1))
print(f"{'Rank':>4s}  {'Tuple':>50s}  {'ρ':>10s}  {'δ (%)':>10s}")
for rank, (name, cat, rhos) in enumerate(ranked[:20], 1):
    r = rhos[idx_10t]
    d = (r - 1) * 100
    print(f"{rank:4d}  {name:>50s}  {r:10.6f}  {d:+10.4f}%")

# Also at 1 TeV
idx_1t = np.argmin(np.abs(mu - 1e3))
print(f"\n{'='*80}")
print(f"TOP 20 TUPLES AT μ = 1 TeV ({mu[idx_1t]:.0f} GeV)")
print(f"{'='*80}")
ranked_1t = sorted(all_tuples, key=lambda x: abs(x[2][idx_1t] - 1))
print(f"{'Rank':>4s}  {'Tuple':>50s}  {'ρ':>10s}  {'δ (%)':>10s}")
for rank, (name, cat, rhos) in enumerate(ranked_1t[:20], 1):
    r = rhos[idx_1t]
    d = (r - 1) * 100
    print(f"{rank:4d}  {name:>50s}  {r:10.6f}  {d:+10.4f}%")

# ================================================================
# FIGURE 1: ρ (not |ρ-1|) for best tuples, M_Z to M_Planck
# ================================================================
fig, ax = plt.subplots(1, 1, figsize=(10, 7))

# Pure-sector colors (main paper)
colors_pure = {
    'K(e,μ,τ)': '#d62728',
    'K⁻¹(d,s,b)': '#1f77b4',
    'K(1/s,1/c,1/t)₊₊₋': '#ff7f0e',
}
# All colors including mixed (supplemental)
colors = dict(colors_pure)
colors.update({
    'K(t,b,τ)': '#9467bd',
    'K(u,μ,τ)': '#e377c2',
    'K⁻¹(d,s,τ)': '#bcbd22',
})
styles = {
    'K(e,μ,τ)': '-',
    'K⁻¹(d,s,b)': '-',
    'K(1/s,1/c,1/t)₊₊₋': '--',
    'K(t,b,τ)': ':',
    'K(u,μ,τ)': '--',
    'K⁻¹(d,s,τ)': ':',
}

# Main paper: pure-sector only
for name, rhos in named.items():
    if name in colors_pure:
        lw = 3.0 if name in ('K(e,μ,τ)', 'K⁻¹(d,s,b)') else 2.0
        ax.semilogx(mu, rhos, color=colors_pure[name], linewidth=lw,
                    linestyle=styles.get(name, '-'), label=name)

# AHS validation markers
ahs_mu_vals = np.array([91.1876, 1e3, 1e4, 1e7])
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
ahs_rho_lep = [rho(koide(ahs_data['ye'][i], ahs_data['ymu'][i], ahs_data['ytau'][i])) for i in range(4)]
ahs_rho_inv_d = [rho(koide_inv(ahs_data['yd'][i], ahs_data['ys'][i], ahs_data['yb'][i])) for i in range(4)]

ax.plot(ahs_mu_vals, ahs_rho_lep, 'o', color=colors_pure['K(e,μ,τ)'], markersize=7,
        markeredgecolor='black', markeredgewidth=0.5, zorder=15)
ax.plot(ahs_mu_vals, ahs_rho_inv_d, 's', color=colors_pure['K⁻¹(d,s,b)'], markersize=7,
        markeredgecolor='black', markeredgewidth=0.5, zorder=15, label='AHS data')

ax.axhline(1.0, color='black', linewidth=1, alpha=0.5)
ax.fill_between([mu[0], mu[-1]], 0.998, 1.002, color='gold', alpha=0.12,
                label=r'$|\rho-1| < 0.2\%$')

for s, lbl in [(1e3,'1 TeV'),(2e16,r'$M_{\rm GUT}$')]:
    ax.axvline(s, color='gray', linestyle=':', alpha=0.2)
    ax.text(s*1.3, 1.056, lbl, fontsize=8, color='gray')

ax.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax.set_ylabel(r'$\rho = \langle z_i^2\rangle / z_0^2 = 3K - 1$', fontsize=13)
ax.set_title(r'Charge-lattice ratio $\rho$ under RG flow (PyR@TE 2-loop + 1-loop below $M_Z$)', fontsize=14)
ax.legend(fontsize=9, loc='upper left', ncol=2)
ax.set_xlim(mu[0], mu[-1])
ax.set_ylim(0.94, 1.06)

plt.tight_layout()
plt.savefig('figures/rho_best_planck.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/rho_best_planck.png', dpi=150, bbox_inches='tight')
print("\nSaved figures/rho_best_planck.{pdf,png}")

# ================================================================
# FIGURE 2: Pure-sector tuples only (no mixed), log y-axis
# ================================================================
fig2, ax2 = plt.subplots(1, 1, figsize=(10, 7))

cat_colors = {'quark': '#2166ac', 'lepton': '#b2182b', 'mixed': '#888888'}
from matplotlib.lines import Line2D

# Count by category
n_quark = sum(1 for _,c,_ in all_tuples if c == 'quark')
n_lepton = sum(1 for _,c,_ in all_tuples if c == 'lepton')
n_mixed = sum(1 for _,c,_ in all_tuples if c == 'mixed')
print(f"Tuples: {n_quark} quark-only, {n_lepton} lepton-only, {n_mixed} mixed")

# Plot ALL quark-only and lepton-only tuples (no mixed)
for name, cat, rhos in all_tuples:
    if cat == 'mixed':
        continue
    rhos_clip = np.clip(rhos, -10, 10)
    ax2.plot(mu, rhos_clip, '-', color=cat_colors[cat],
             alpha=0.12, linewidth=0.5)

# Highlights (pure-sector ones only — K(t,b,τ) is mixed q+l, goes to supplemental)
highlight_order = ['K(e,μ,τ)', 'K⁻¹(d,s,b)', 'K(1/s,1/c,1/t)₊₊₋']
for hname in highlight_order:
    if hname in named and hname in colors:
        ax2.plot(mu, named[hname], color=colors[hname], linewidth=2.5,
                 linestyle=styles.get(hname, '-'), label=hname, zorder=10)

ax2.axhline(1.0, color='black', linewidth=1.5, alpha=0.6)

ax2.set_xscale('log')

cat_handles = [
    Line2D([0],[0], color='#2166ac', alpha=0.5, lw=2, label=f'quark-only ({n_quark})'),
    Line2D([0],[0], color='#b2182b', alpha=0.5, lw=2, label=f'lepton-only ({n_lepton})'),
]
leg1 = ax2.legend(handles=cat_handles, loc='upper right', fontsize=8,
                  title='all pure-sector tuples')

hl_handles = [Line2D([0],[0], color=colors[h], lw=2,
              linestyle=styles.get(h,'-'), label=h) for h in highlight_order
              if h in colors]
leg2 = ax2.legend(handles=hl_handles, loc='lower left', fontsize=8,
                  title='best tuples')
ax2.add_artist(leg1)

ax2.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax2.set_ylabel(r'$\rho = \langle z_i^2\rangle / z_0^2$', fontsize=13)
ax2.set_title(r'Pure-sector Koide triples: $\rho$ from $M_Z$ to $M_{\rm Planck}$ (no mixed)', fontsize=14)
ax2.set_xlim(mu[0], mu[-1])
ax2.set_ylim(0, 10)

plt.tight_layout()
plt.savefig('figures/density_planck.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/density_planck.png', dpi=150, bbox_inches='tight')
print("Saved figures/density_planck.{pdf,png}")

# ================================================================
# FIGURE 2b: ALL tuples including mixed (SUPPLEMENTAL)
# ================================================================
fig2b, ax2b = plt.subplots(1, 1, figsize=(10, 7))

for name, cat, rhos in all_tuples:
    rhos_clip = np.clip(rhos, 0.05, 100)
    ax2b.plot(mu, rhos_clip, '-', color=cat_colors[cat],
              alpha=0.04, linewidth=0.4)

highlight_all = ['K(e,μ,τ)', 'K⁻¹(d,s,b)', 'K(1/s,1/c,1/t)₊₊₋',
                 'K(t,b,τ)', 'K(u,μ,τ)']
for hname in highlight_all:
    if hname in named and hname in colors:
        ax2b.plot(mu, named[hname], color=colors[hname], linewidth=2.5,
                  linestyle=styles.get(hname, '-'), label=hname, zorder=10)

ax2b.axhline(1.0, color='black', linewidth=1.5, alpha=0.6)
ax2b.set_xscale('log')
ax2b.set_yscale('log')

cat_handles_all = [
    Line2D([0],[0], color='#2166ac', alpha=0.4, lw=2, label=f'quark-only ({n_quark})'),
    Line2D([0],[0], color='#b2182b', alpha=0.4, lw=2, label=f'lepton-only ({n_lepton})'),
    Line2D([0],[0], color='#888888', alpha=0.4, lw=2, label=f'mixed q+ℓ ({n_mixed})'),
]
leg1b = ax2b.legend(handles=cat_handles_all, loc='upper right', fontsize=8,
                    title='background')
hl_handles_all = [Line2D([0],[0], color=colors[h], lw=2,
              linestyle=styles.get(h,'-'), label=h) for h in highlight_all
              if h in colors]
leg2b = ax2b.legend(handles=hl_handles_all, loc='lower left', fontsize=8,
                    title='best tuples')
ax2b.add_artist(leg1b)

ax2b.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax2b.set_ylabel(r'$\rho = \langle z_i^2\rangle / z_0^2$', fontsize=13)
ax2b.set_title(r'All Koide triples (including mixed): $\rho$ from $M_Z$ to $M_{\rm Planck}$', fontsize=14)
ax2b.set_xlim(mu[0], mu[-1])
ax2b.set_ylim(0.05, 100)

plt.tight_layout()
plt.savefig('figures/density_planck_all_supp.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/density_planck_all_supp.png', dpi=150, bbox_inches='tight')
print("Saved figures/density_planck_all_supp.{pdf,png}")

# ================================================================
# FIGURE 3: Zoom near ρ = 1 (pure-sector only)
# ================================================================
fig3, ax3 = plt.subplots(1, 1, figsize=(10, 7))

for name, cat, rhos in all_tuples:
    if cat == 'mixed':
        continue
    rhos_clip = np.clip(rhos, 0.9, 1.1)
    ax3.semilogx(mu, rhos_clip, '-', color=cat_colors[cat],
                 alpha=0.08, linewidth=0.5)

for hname in highlight_order:
    if hname in named and hname in colors:
        ax3.semilogx(mu, named[hname], color=colors[hname], linewidth=2.5,
                    linestyle=styles.get(hname, '-'), label=hname, zorder=10)

ax3.axhline(1.0, color='black', linewidth=1.5, alpha=0.6)
ax3.fill_between([mu[0], mu[-1]], 0.998, 1.002, color='gold', alpha=0.15)

ax3.add_artist(ax3.legend(handles=cat_handles, loc='upper right', fontsize=8, title='pure-sector'))
ax3.legend(handles=hl_handles, loc='lower left', fontsize=8, title='best tuples')

ax3.set_xlabel(r'$\mu$ [GeV]', fontsize=13)
ax3.set_ylabel(r'$\rho$', fontsize=13)
ax3.set_title(r'Zoom: $\rho$ near 1 — pure-sector tuples only', fontsize=14)
ax3.set_xlim(mu[0], mu[-1])
ax3.set_ylim(0.93, 1.07)

plt.tight_layout()
plt.savefig('figures/density_planck_zoom.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/density_planck_zoom.png', dpi=150, bbox_inches='tight')
print("Saved figures/density_planck_zoom.{pdf,png}")
