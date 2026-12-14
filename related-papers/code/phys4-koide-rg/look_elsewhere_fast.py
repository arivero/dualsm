#!/usr/bin/env python3
"""
look_elsewhere_fast.py — Vectorized Monte Carlo for look-elsewhere effect.

For each trial: draw 9 random masses log-uniform in [y_e, y_b],
compute K for all C(9,3)×4 = 336 direct + 336 inverse = 672
correlated evaluations, and find the best |K - 2/3|. Equal direct
and inverse marginal distributions do not make the searches redundant.
"""
import json
import numpy as np
from itertools import combinations
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Pre-compute triple indices
idx_triples = list(combinations(range(9), 3))
n_triples = len(idx_triples)  # 84
# Pre-compute sign patterns (s1 always +1)
signs = np.array([[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1]], dtype=float)
n_signs = len(signs)

# SM Yukawa couplings at M_Z
y_e   = 2.777e-6
y_mu  = 5.850e-4
y_tau = 0.9938e-2
y_u   = 7.04e-6
y_c   = 3.56e-3
y_t   = 0.967
y_d   = 1.54e-5
y_s   = 3.06e-4
y_b   = 1.630e-2

# Range: electron to beauty (log10: -5.56 to -1.79)
log_min = np.log10(y_e)   # ~ -5.56
log_max = np.log10(y_b)   # ~ -1.79

def best_delta_batch(masses_batch, return_separate=False):
    """
    masses_batch: (N, 9) array of mass sets.
    Returns: (N,) array of best |K - 2/3| across all triples and signs,
    for both direct and inverse masses.
    If return_separate=True, returns (best_direct, best_inverse) separately.
    """
    N = masses_batch.shape[0]
    best_dir = np.full(N, np.inf)
    best_inv = np.full(N, np.inf)

    for which in ['direct', 'inverse']:
        if which == 'inverse':
            m = 1.0 / masses_batch
        else:
            m = masses_batch

        for (i, j, k) in idx_triples:
            m1, m2, m3 = m[:, i], m[:, j], m[:, k]  # (N,)
            sq1, sq2, sq3 = np.sqrt(m1), np.sqrt(m2), np.sqrt(m3)
            num = m1 + m2 + m3  # (N,)

            for s in signs:
                den = (s[0]*sq1 + s[1]*sq2 + s[2]*sq3)**2  # (N,)
                mask = den > 1e-30
                K = np.where(mask, num/den, np.inf)
                delta = np.abs(K - 2/3)
                if which == 'direct':
                    best_dir = np.minimum(best_dir, delta)
                else:
                    best_inv = np.minimum(best_inv, delta)

    if return_separate:
        return best_dir, best_inv
    return np.minimum(best_dir, best_inv)

# Real SM
sm = np.array([y_u, y_c, y_t, y_d, y_s, y_b, y_e, y_mu, y_tau])
sm_best = best_delta_batch(sm.reshape(1, 9))[0]
sm_best_pct = sm_best / (2/3) * 100
print(f"SM best |K - 2/3|: {sm_best:.2e} = {sm_best_pct:.4f}%")

# === Monte Carlo ===
N_trials = 1_000_000
seed = 42
rng = np.random.default_rng(seed)
batch_size = 10000

print(f"\nDrawing 9 masses log-uniform in [y_e, y_b] = [10^{log_min:.2f}, 10^{log_max:.2f}]")
print(f"Testing C(9,3)×4 direct + C(9,3)×4 inverse = 672 correlated evaluations per mass set")
print(f"Trials: {N_trials:,}")
print("=" * 60)

all_best_dir = []
all_best_inv = []
for start in range(0, N_trials, batch_size):
    end = min(start + batch_size, N_trials)
    n = end - start
    masses = 10**(rng.uniform(log_min, log_max, (n, 9)))
    bd, bi = best_delta_batch(masses, return_separate=True)
    all_best_dir.append(bd)
    all_best_inv.append(bi)
    if start % 200000 == 0 and start > 0:
        print(f"  {start:,} done...")

all_best_dir = np.concatenate(all_best_dir)
all_best_inv = np.concatenate(all_best_inv)
all_best = np.minimum(all_best_dir, all_best_inv)
all_best_pct = all_best / (2/3) * 100
all_best_dir_pct = all_best_dir / (2/3) * 100
all_best_inv_pct = all_best_inv / (2/3) * 100

# Statistics
print(f"\nMedian best |ε|: {np.median(all_best_pct):.2f}%")
print(f"Min best |ε|:    {np.min(all_best_pct):.4f}%")
print(f"SM result:       {sm_best_pct:.4f}%")

print(f"\nCDF of best |ε|% (direct-or-inverse union, 672 evaluations per mass set):")
print(f"  {'threshold':>12s}  {'P(best < thresh)':>18s}  {'1/P':>10s}")
for t in [0.0003, 0.001, 0.01, 0.05, 0.1, 0.17, 0.2, 0.5, 1.0, 2.0, 5.0]:
    p = np.mean(all_best_pct < t)
    inv = f"{1/p:.0f}" if p > 0 else "inf"
    print(f"  {t:>11.4f}%  {p:>18.6f}  {inv:>10s}")

# Count paired events on each mass set; no independence assumption is used.
summary = {
    'script': 'look_elsewhere_fast.py',
    'numpy_version': np.__version__,
    'n_trials': N_trials,
    'rng': {
        'api': 'numpy.random.default_rng',
        'seed': seed,
        'bit_generator': type(rng.bit_generator).__name__,
    },
    'sampling': {
        'distribution': 'independent log-uniform masses',
        'mass_count': 9,
        'lower_bound': y_e,
        'upper_bound': y_b,
        'batch_size': batch_size,
    },
    'statistic': 'min(abs(K - 2/3) / (2/3))',
    'evaluations_per_trial': {
        'direct': n_triples * n_signs,
        'inverse': n_triples * n_signs,
        'combined': 2 * n_triples * n_signs,
        'independence_assumed': False,
    },
    'threshold_comparison': 'strictly less than',
    'results': [],
}
print("\nPaired direct/inverse event counts:")
print(f"  {'threshold':>12s}  {'direct':>10s}  {'inverse':>10s}  {'intersection':>12s}  {'union':>10s}")
for t in [0.0003, 0.001, 0.17]:
    direct = all_best_dir_pct < t
    inverse = all_best_inv_pct < t
    counts = {
        'direct': int(np.count_nonzero(direct)),
        'inverse': int(np.count_nonzero(inverse)),
        'intersection': int(np.count_nonzero(direct & inverse)),
        'union': int(np.count_nonzero(direct | inverse)),
    }
    probabilities = {f'p_{name}': count / N_trials for name, count in counts.items()}
    p = probabilities['p_union']
    summary['results'].append({
        'threshold_percent': t,
        'threshold_relative': t / 100,
        **counts,
        **probabilities,
        'reciprocal_p_union': 1 / p if p else None,
        'p_union_standard_error': float(np.sqrt(p * (1 - p) / N_trials)),
    })
    print(f"  {t:>11.4f}%  {counts['direct']:>10d}  {counts['inverse']:>10d}  "
          f"{counts['intersection']:>12d}  {counts['union']:>10d}")
Path('data').mkdir(exist_ok=True)
Path('data/look_elsewhere_summary.json').write_text(
    json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print("Saved data/look_elsewhere_summary.json")

# === Plot ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

# Panel 1: Histogram — separate direct (blue) and inverse (red)
bins = np.logspace(-3.5, 2.5, 80)
ax1.hist(all_best_dir_pct, bins=bins, color='#2166ac', edgecolor='white',
         alpha=0.45, linewidth=0.3, label='Direct K(m) [336 evaluations/set]')
ax1.hist(all_best_inv_pct, bins=bins, color='#d73027', edgecolor='white',
         alpha=0.45, linewidth=0.3, label='Inverse K(1/m) [336 evaluations/set]')
ax1.set_xscale('log')

ax1.axvline(0.0003, color='#d73027', linewidth=2.5, linestyle='-',
            label=r"K$^{-1}$(d,s,b) $\overline{\rm MS}$ = 0.0003%", zorder=10)
ax1.axvline(0.17, color='#2166ac', linewidth=2.5, linestyle='-',
            label=r"K(e,$\mu$,$\tau$) $\overline{\rm MS}$ = 0.17%", zorder=10)
ax1.axvline(0.001, color='#2166ac', linewidth=2, linestyle='--',
            label=r"K(e,$\mu$,$\tau$) pole = 0.001%", zorder=10)

ax1.set_xlabel(r'Best $|\epsilon|$ (%) within each search', fontsize=12)
ax1.set_ylabel('Count', fontsize=12)
ax1.set_title(f'Direct and inverse marginals ({N_trials//1000}k mass sets)', fontsize=13)
ax1.legend(fontsize=9, loc='upper left', framealpha=0.95).set_zorder(20)
ax1.set_xlim(1e-4, 300)

# Panel 2: CDF
sorted_pct = np.sort(all_best_pct)
cdf = np.arange(1, len(sorted_pct)+1) / len(sorted_pct)
ax2.plot(sorted_pct, cdf, color='steelblue', linewidth=2)
ax2.set_xscale('log')

ax2.axvline(0.0003, color='#d73027', linewidth=2.5, linestyle='-',
            label=r"K$^{-1}$(d,s,b) $\overline{\rm MS}$", zorder=10)
ax2.axvline(0.17, color='#2166ac', linewidth=2.5, linestyle='-',
            label=r"K(e,$\mu$,$\tau$) $\overline{\rm MS}$", zorder=10)
ax2.axvline(0.001, color='#2166ac', linewidth=2, linestyle='--',
            label=r"K(e,$\mu$,$\tau$) pole", zorder=10)

ax2.set_xlabel(r'Best $|\epsilon|$ (%) over both searches', fontsize=12)
ax2.set_ylabel(r'P(direct or inverse best $|\epsilon|$ < threshold)', fontsize=12)
ax2.set_title('CDF for the direct-or-inverse union', fontsize=13)
ax2.legend(fontsize=9, loc='lower right')
ax2.set_xlim(1e-4, 300)
ax2.set_ylim(0, 1)
ax2.axhline(0.05, color='gray', linestyle=':', alpha=0.5)
ax2.text(0.02, 0.055, '5%', fontsize=9, color='gray',
         transform=ax2.get_yaxis_transform(), ha='left', va='bottom')

plt.suptitle(
    f'9 random masses log-uniform in [$y_e$, $y_b$], '
    f'336 direct + 336 inverse correlated evaluations per set',
    fontsize=13, y=1.01)
plt.tight_layout()
plt.savefig('figures/look_elsewhere.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/look_elsewhere.png', dpi=150, bbox_inches='tight')
print("\nSaved figures/look_elsewhere.{pdf,png}")

# === P-values for SM ===
print("\n" + "=" * 60)
print("P-VALUES FOR SM KOIDE RELATIONS")
print("=" * 60)
p_inv_d = np.mean(all_best_pct < 0.0003)
p_chain = np.mean(all_best_pct < 0.046)
p_lep = np.mean(all_best_pct < 0.17)
print(f"  P(best < 0.0003% like K⁻¹(d,s,b))       = {p_inv_d:.6f}" +
      (f" = 1/{1/p_inv_d:.0f}" if p_inv_d > 0 else " < 1/10^6"))
print(f"  P(best < 0.046% like K(1/s,1/c,1/t)₊₊₋) = {p_chain:.6f}" +
      (f" = 1/{1/p_chain:.0f}" if p_chain > 0 else " < 1/10^6"))
print(f"  P(best < 0.17% like K(e,μ,τ))            = {p_lep:.4f}" +
      (f" = 1/{1/p_lep:.0f}" if p_lep > 0 else " < 1/10^6"))
