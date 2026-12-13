#!/usr/bin/env python3
"""
plot_density.py — Density landscape of Koide tuples at AHS scales.

Main paper: pure-sector only (quark-only or lepton-only, no mixed q+l).
  u+d and 0 entries shown at 50% alpha (exotic).
Supplemental: includes mixed quark+lepton tuples.
"""
import numpy as np
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

def has_mixed_direct_inverse(n1, n2, n3):
    """Reject tuples that mix direct masses and inverse masses."""
    inv = [nm.startswith('1/') for nm in [n1, n2, n3]]
    if any(inv) and not all(inv):
        return True
    bases = [nm.replace('1/','') for nm in [n1, n2, n3]]
    return len(bases) != len(set(bases))

def koide_signed(masses, signs):
    m = np.array(masses, dtype=float)
    s = np.array(signs, dtype=float)
    num = np.sum(m)
    den = np.sum(s * np.sqrt(np.abs(m)))**2
    if den < 1e-30:
        return np.inf
    return num / den

def rho(K):
    return 3*K - 1

# === AHS data ===
scales = [91.2, 1e3, 1e4, 1e7]
scale_labels = [r'$M_Z$', '1 TeV', '10 TeV', r'$10^7$ GeV']

particles = {
    'u':   [7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6],
    'c':   [3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3],
    't':   [0.967,   0.788,   0.646,   0.445],
    'd':   [1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5],
    's':   [3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4],
    'b':   [1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2],
    'e':   [2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6],
    'μ':   [5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4],
    'τ':   [0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2],
}
particles['u+d'] = [particles['u'][i] + particles['d'][i] for i in range(4)]
particles['0']   = [0, 0, 0, 0]

all_entries = [(name, particles[name]) for name in particles]
# Add inverses
for name in list(particles.keys()):
    if name != '0':
        vals = particles[name]
        if all(v > 0 for v in vals):
            all_entries.append(('1/'+name, [1.0/v for v in vals]))

quarks = {'u','c','t','d','s','b'}
leptons = {'e','μ','τ'}
specials = {'u+d','0'}
sign_patterns = [(1,1,1), (1,1,-1), (1,-1,1), (1,-1,-1)]

def categorize(n1, n2, n3):
    base = {n.replace('1/','') for n in [n1, n2, n3]}
    has_q = bool(base & (quarks | specials))
    has_l = bool(base & leptons)
    if has_q and has_l: return 'mixed'
    elif has_l: return 'lepton'
    else: return 'quark'

def has_exotic(n1, n2, n3):
    """True if tuple contains u+d or 0."""
    base = {n.replace('1/','') for n in [n1, n2, n3]}
    return bool(base & specials)

# Compute all tuples: (name, cat, rhos, best_delta, is_inv, is_exotic)
all_tuples = []
skipped = 0
for (n1, v1), (n2, v2), (n3, v3) in combinations(all_entries, 3):
    if has_mixed_direct_inverse(n1, n2, n3):
        skipped += 1
        continue
    cat = categorize(n1, n2, n3)
    exotic = has_exotic(n1, n2, n3)
    for s1, s2, s3 in sign_patterns:
        if n1 == '0' and s1 == -1: continue
        if n2 == '0' and s2 == -1: continue
        if n3 == '0' and s3 == -1: continue
        rhos = []
        valid = True
        for i in range(4):
            m = [v1[i], v2[i], v3[i]]
            if any(np.isinf(x) for x in m):
                valid = False; break
            K = koide_signed(m, [s1, s2, s3])
            if np.isinf(K) or np.isnan(K):
                valid = False; break
            rhos.append(rho(K))
        if not valid:
            continue
        best_delta = min(abs(r - 1) for r in rhos)
        sign_str = f"({'+' if s1>0 else '-'},{'+' if s2>0 else '-'},{'+' if s3>0 else '-'})"
        name = f"K({n1},{n2},{n3}) {sign_str}"
        is_inv = all(nm.startswith('1/') for nm in [n1, n2, n3])
        all_tuples.append((name, cat, rhos, best_delta, is_inv, exotic))

all_tuples.sort(key=lambda x: x[3])

n_pure = sum(1 for t in all_tuples if t[1] != 'mixed')
n_mixed = sum(1 for t in all_tuples if t[1] == 'mixed')
n_exotic = sum(1 for t in all_tuples if t[5])
print(f"Total: {len(all_tuples)} (skipped {skipped} direct/inverse mixed)")
print(f"  Pure-sector: {n_pure} | Mixed q+l: {n_mixed} | Exotic (u+d,0): {n_exotic}")

x_pos = np.array([0, 1, 2, 3])
cat_colors = {'quark': '#2166ac', 'lepton': '#b2182b', 'mixed': '#999999'}

# Pure-sector highlights only (no mixed q+l)
highlights_pure = [
    ('K(1/d,1/s,1/b)', '#d73027', 2.5),
    ('K(e,μ,τ)', '#4575b4', 2.5),
    ('K(1/c,1/t,1/s)', '#f46d43', 2.0),
]
# All highlights including mixed (for supplemental)
highlights_all = highlights_pure + [
    ('K(u,μ,τ)', '#74add1', 1.8),
    ('K(t,b,τ)', '#8c510a', 1.8),
    ('K(1/d,1/s,1/τ)', '#1b7837', 1.8),
]

def plot_landscape(tuples, highlights, title, ylim, fname, alpha_q=0.9, alpha_l=0.9,
                   alpha_exotic=0.5, alpha_mixed=0.06, show_mixed=True):
    fig, ax = plt.subplots(1, 1, figsize=(10, 7))
    for name, cat, rs, bd, inv, exo in tuples:
        if cat == 'mixed' and not show_mixed:
            continue
        if cat == 'mixed':
            a = alpha_mixed
        elif exo:
            a = alpha_exotic
        elif cat == 'quark':
            a = alpha_q
        else:
            a = alpha_l
        ax.plot(x_pos, rs, '-', color=cat_colors[cat], alpha=a, linewidth=0.5)
    for target, color, lw in highlights:
        for name, cat, rs, bd, inv, exo in tuples:
            if target in name:
                ax.plot(x_pos, rs, 'o-', color=color, linewidth=lw,
                        markersize=5, label=name.split(')')[0]+')', zorder=10)
                break
    ax.axhline(1.0, color='black', linewidth=1.5, linestyle='-', alpha=0.8)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(scale_labels, fontsize=12)
    ax.set_ylabel(r'$\rho = 3K - 1$', fontsize=13)
    ax.set_title(title, fontsize=14)
    ax.set_ylim(ylim)
    ax.set_xlim(-0.3, 3.5)
    # Legends
    leg_items = []
    if show_mixed:
        leg_items = [
            Line2D([0],[0], color='#2166ac', alpha=alpha_q, lw=2, label='quark-only'),
            Line2D([0],[0], color='#b2182b', alpha=alpha_l, lw=2, label='lepton-only'),
            Line2D([0],[0], color='#999999', alpha=alpha_mixed, lw=2, label='mixed q+ℓ'),
        ]
    else:
        leg_items = [
            Line2D([0],[0], color='#2166ac', alpha=alpha_q, lw=2, label='quark-only'),
            Line2D([0],[0], color='#b2182b', alpha=alpha_l, lw=2, label='lepton-only'),
        ]
    leg1 = ax.legend(handles=leg_items, loc='upper left', fontsize=9, title='Background')
    hl = [Line2D([0],[0], color=c, lw=w, marker='o', ms=4, label=t) for t,c,w in highlights]
    ax.legend(handles=hl, loc='lower left' if ylim[0] < 0 else 'upper right', fontsize=8, title='Best tuples')
    ax.add_artist(leg1)
    plt.tight_layout()
    plt.savefig(f'figures/{fname}.pdf', dpi=300, bbox_inches='tight')
    plt.savefig(f'figures/{fname}.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved figures/{fname}.{{pdf,png}}")

# === MAIN PAPER: pure-sector only ===
plot_landscape(all_tuples, highlights_pure,
    r'Koide landscape: $\rho$ for pure-sector triples',
    (-1, 5), 'density_landscape', show_mixed=False)

plot_landscape(all_tuples, highlights_pure,
    r'Zoom: $\rho$ near 1 for pure-sector triples',
    (0.95, 1.05), 'rho_landscape_zoom',
    alpha_q=0.9, alpha_l=0.9, alpha_exotic=0.5, show_mixed=False)

plot_landscape(all_tuples, highlights_pure,
    r'$\rho$ for pure-sector Koide triples',
    (-1, 5), 'rho_landscape', show_mixed=False)

# === SUPPLEMENTAL: all tuples including mixed ===
plot_landscape(all_tuples, highlights_all,
    r'Koide landscape: $\rho$ for ALL triples (incl. mixed q+ℓ)',
    (-1, 5), 'density_landscape_supp',
    alpha_q=0.9, alpha_l=0.9, alpha_exotic=0.5, alpha_mixed=0.06, show_mixed=True)

plot_landscape(all_tuples, highlights_all,
    r'Zoom: ALL triples near $\rho = 1$ (incl. mixed q+ℓ)',
    (0.95, 1.05), 'rho_landscape_zoom_supp',
    alpha_q=0.9, alpha_l=0.9, alpha_exotic=0.5, alpha_mixed=0.3, show_mixed=True)

# === HISTOGRAM: best |rho-1| — pure-sector only (main) ===
fig2, ax2 = plt.subplots(1, 1, figsize=(8, 5))
bins = np.logspace(-2, 3, 60)
pure_dir = [bd*100 for _, cat, _, bd, inv, _ in all_tuples if cat != 'mixed' and not inv]
pure_inv = [bd*100 for _, cat, _, bd, inv, _ in all_tuples if cat != 'mixed' and inv]
ax2.hist(pure_dir, bins=bins, color='#2166ac', edgecolor='white',
         alpha=0.5, label=f'Direct K(m) [{len(pure_dir)}]')
ax2.hist(pure_inv, bins=bins, color='#d73027', edgecolor='white',
         alpha=0.5, label=f'Inverse K(1/m) [{len(pure_inv)}]')
ax2.set_xscale('log')
ax2.axvline(0.0003, color='#d73027', linewidth=2.5, linestyle='-',
            label=r'K$^{-1}$(d,s,b) = 0.0003%', zorder=10)
ax2.axvline(0.17, color='#2166ac', linewidth=2.5, linestyle='-',
            label=r'K(e,$\mu$,$\tau$) = 0.17%', zorder=10)
ax2.axvline(1.0, color='gray', linewidth=1, linestyle=':')
ax2.set_xlabel(r'Best $|\rho - 1|$ (%) across all scales', fontsize=12)
ax2.set_ylabel('Number of tuples', fontsize=12)
ax2.set_title('Best Koide deviations (pure-sector only)', fontsize=13)
ax2.legend(fontsize=9)
plt.tight_layout()
plt.savefig('figures/best_delta_histogram.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/best_delta_histogram.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved figures/best_delta_histogram.{pdf,png}")

# === HISTOGRAM: supplemental (all tuples including mixed) ===
fig2s, ax2s = plt.subplots(1, 1, figsize=(8, 5))
all_dir = [bd*100 for _, _, _, bd, inv, _ in all_tuples if not inv]
all_inv = [bd*100 for _, _, _, bd, inv, _ in all_tuples if inv]
ax2s.hist(all_dir, bins=bins, color='#2166ac', edgecolor='white',
          alpha=0.5, label=f'Direct K(m) [{len(all_dir)}]')
ax2s.hist(all_inv, bins=bins, color='#d73027', edgecolor='white',
          alpha=0.5, label=f'Inverse K(1/m) [{len(all_inv)}]')
ax2s.set_xscale('log')
ax2s.axvline(0.0003, color='#d73027', linewidth=2.5, linestyle='-',
             label=r'K$^{-1}$(d,s,b) = 0.0003%', zorder=10)
ax2s.axvline(0.17, color='#2166ac', linewidth=2.5, linestyle='-',
             label=r'K(e,$\mu$,$\tau$) = 0.17%', zorder=10)
ax2s.axvline(1.0, color='gray', linewidth=1, linestyle=':')
ax2s.set_xlabel(r'Best $|\rho - 1|$ (%) across all scales', fontsize=12)
ax2s.set_ylabel('Number of tuples', fontsize=12)
ax2s.set_title('Best Koide deviations (all tuples incl. mixed q+ℓ)', fontsize=13)
ax2s.legend(fontsize=9)
plt.tight_layout()
plt.savefig('figures/best_delta_histogram_supp.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/best_delta_histogram_supp.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved figures/best_delta_histogram_supp.{pdf,png}")

# === HISTOGRAM of rho at 1 TeV — pure-sector only ===
fig4, ax4 = plt.subplots(1, 1, figsize=(8, 5))
scale_idx = 1  # 1 TeV
pure_dir_1t = [rs[scale_idx] for _, cat, rs, _, inv, _ in all_tuples if cat != 'mixed' and not inv]
pure_inv_1t = [rs[scale_idx] for _, cat, rs, _, inv, _ in all_tuples if cat != 'mixed' and inv]
bins4 = np.linspace(0, 2, 80)
# filter to [0, 2] range for counts in legend
dir_in_range = [r for r in pure_dir_1t if 0 <= r <= 2]
inv_in_range = [r for r in pure_inv_1t if 0 <= r <= 2]
ax4.hist(pure_dir_1t, bins=bins4, color='#2166ac', edgecolor='white',
         alpha=0.5, label=f'Direct K(m) [{len(dir_in_range)}/{len(pure_dir_1t)}]')
ax4.hist(pure_inv_1t, bins=bins4, color='#d73027', edgecolor='white',
         alpha=0.5, label=f'Inverse K(1/m) [{len(inv_in_range)}/{len(pure_inv_1t)}]')
ax4.axvline(1.0, color='black', linewidth=2, linestyle='-', alpha=0.8,
            label=r'$\rho = 1$ (exact Koide)')
ax4.set_xlim(0, 2)
ax4.set_xlabel(r'$\rho = 3K - 1$ at 1 TeV', fontsize=12)
ax4.set_ylabel('Number of tuples', fontsize=12)
ax4.set_title(r'Distribution of $\rho$ at 1 TeV (pure-sector, linear)', fontsize=13)
ax4.legend(fontsize=10)
plt.tight_layout()
plt.savefig('figures/rho_histogram_1tev.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/rho_histogram_1tev.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved figures/rho_histogram_1tev.{pdf,png}")
