#!/usr/bin/env python3
"""
look_elsewhere.py — Section D: How likely is Koide by chance?

Monte Carlo: draw 9 random "quark masses" from log-uniform distribution,
compute ALL Koide tuples, find the best. Repeat 10^6 times.
Compare to the real SM result.
"""
import numpy as np
from itertools import combinations, product

def koide_signed(m1, m2, m3, s1, s2, s3):
    num = m1 + m2 + m3
    den = (s1*np.sqrt(m1) + s2*np.sqrt(m2) + s3*np.sqrt(m3))**2
    if den < 1e-60:
        return np.inf
    return num / den

def best_koide_delta(masses_9):
    """Find best |K - 2/3| over all triples and sign patterns."""
    best = np.inf
    for i, j, k in combinations(range(9), 3):
        m1, m2, m3 = masses_9[i], masses_9[j], masses_9[k]
        for s1 in [1]:  # s1 always +1 (overall sign doesn't matter)
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    K = koide_signed(m1, m2, m3, s1, s2, s3)
                    if np.isfinite(K):
                        d = abs(K - 2/3)
                        if d < best:
                            best = d
    return best

# Real SM values (AHS at M_Z)
sm_masses = np.array([7.04e-6, 3.56e-3, 0.967,     # u, c, t
                       1.54e-5, 3.06e-4, 1.630e-2,   # d, s, b
                       2.777e-6, 5.850e-4, 0.9938e-2])  # e, mu, tau

# Also include inverses in the real SM scan
sm_with_inv = np.concatenate([sm_masses, 1.0/sm_masses])

sm_best_direct = best_koide_delta(sm_masses)
print(f"SM best |K - 2/3| (direct masses only): {sm_best_direct:.2e} ({sm_best_direct/(2/3)*100:.4f}%)")

# For the full scan including inverses, we need to check all 18 entries
# But that's too many combinations. Let's just do C(9,3) direct + C(9,3) inverse
sm_inv = 1.0 / sm_masses
sm_best_inv = best_koide_delta(sm_inv)
print(f"SM best |K - 2/3| (inverse masses only): {sm_best_inv:.2e} ({sm_best_inv/(2/3)*100:.4f}%)")

# === Monte Carlo ===
N_trials = 500000  # 500k for speed; increase to 1M if needed
rng = np.random.default_rng(42)

print(f"\nRunning {N_trials} Monte Carlo trials...")
print(f"Each trial: 9 random masses, check all C(9,3)×4 = 336 Koide tuples")

# Three distributions to test
distributions = {
    'log-uniform[-6,0]': lambda n: 10**(rng.uniform(-6, 0, (n, 9))),
    'log-uniform[-5,-1]': lambda n: 10**(rng.uniform(-5, -1, (n, 9))),
    'SM-like (jitter ±1 dex)': lambda n: sm_masses[None,:] * 10**(rng.normal(0, 1.0, (n, 9))),
}

for dist_name, gen_func in distributions.items():
    print(f"\n{'='*70}")
    print(f"Distribution: {dist_name}")
    print(f"{'='*70}")

    # Generate all at once
    all_masses = gen_func(N_trials)

    best_deltas = np.zeros(N_trials)
    best_deltas_inv = np.zeros(N_trials)

    for trial in range(N_trials):
        masses = all_masses[trial]
        best_deltas[trial] = best_koide_delta(masses)
        best_deltas_inv[trial] = best_koide_delta(1.0/masses)

    # Combine: best of direct or inverse
    best_combined = np.minimum(best_deltas, best_deltas_inv)

    # Convert to percentage
    best_pct = best_combined / (2/3) * 100

    # Statistics
    thresholds = [0.0003, 0.001, 0.01, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0]
    print(f"\nCDF of best |delta|% (direct + inverse):")
    print(f"{'threshold':>12s}  {'P(best < thresh)':>18s}  {'1/P':>10s}")
    for t in thresholds:
        p = np.mean(best_pct < t)
        inv_p = 1.0/p if p > 0 else np.inf
        print(f"{t:>11.4f}%  {p:18.6f}  {inv_p:10.0f}")

    print(f"\n  Median best |delta|: {np.median(best_pct):.2f}%")
    print(f"  Best trial:          {np.min(best_pct):.4f}%")
    print(f"  SM K^-1(d,s,b):      0.0003% (at 1 TeV)")
    print(f"  SM K(e,mu,tau):      0.17%")

# === Make plots ===
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

for ax_idx, (dist_name, gen_func) in enumerate(distributions.items()):
    all_masses = gen_func(N_trials)
    best_d = np.zeros(N_trials)
    best_d_inv = np.zeros(N_trials)
    for trial in range(N_trials):
        best_d[trial] = best_koide_delta(all_masses[trial])
        best_d_inv[trial] = best_koide_delta(1.0/all_masses[trial])
    best_pct = np.minimum(best_d, best_d_inv) / (2/3) * 100

    ax = axes[ax_idx]
    ax.hist(best_pct, bins=np.logspace(-3, 2, 60),
            color='steelblue', edgecolor='white', alpha=0.8)
    ax.set_xscale('log')
    ax.axvline(0.0003, color='red', linewidth=2, linestyle='--',
               label=r'K$^{-1}$(d,s,b) = 0.0003%')
    ax.axvline(0.17, color='blue', linewidth=2, linestyle='--',
               label=r'K(e,$\mu$,$\tau$) = 0.17%')
    ax.set_xlabel(r'Best $|\delta|$ (%) from 336 trials', fontsize=11)
    ax.set_ylabel('Count', fontsize=11)
    ax.set_title(dist_name, fontsize=11)
    ax.legend(fontsize=8)

plt.suptitle(f'Look-elsewhere: best Koide from random masses ({N_trials:,} MC trials)',
             fontsize=13)
plt.tight_layout()
plt.savefig('figures/look_elsewhere.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/look_elsewhere.png', dpi=150, bbox_inches='tight')
print("\nSaved figures/look_elsewhere.{pdf,png}")

# === Joint probability ===
print("\n" + "=" * 70)
print("JOINT PROBABILITY: two independent tuples both near Koide")
print("=" * 70)

# For SM-like distribution, count how often we get
# BOTH a tuple < 0.2% AND a second independent tuple < 0.2%
all_masses = distributions['SM-like (jitter ±1 dex)'](N_trials)
count_two = 0
count_one = 0
for trial in range(N_trials):
    masses = all_masses[trial]
    inv_masses = 1.0/masses
    # Find all good tuples
    good_tuples = []
    for which, m_arr in [('direct', masses), ('inverse', inv_masses)]:
        for idx_combo in combinations(range(9), 3):
            i, j, k = idx_combo
            m1, m2, m3 = m_arr[i], m_arr[j], m_arr[k]
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    K = koide_signed(m1, m2, m3, 1, s2, s3)
                    if np.isfinite(K) and abs(K - 2/3)/(2/3) < 0.002:
                        good_tuples.append((which, idx_combo, (1, s2, s3)))
    if len(good_tuples) >= 1:
        count_one += 1
    # Check for two independent tuples (no shared masses)
    if len(good_tuples) >= 2:
        for a in range(len(good_tuples)):
            for b in range(a+1, len(good_tuples)):
                _, idx_a, _ = good_tuples[a]
                _, idx_b, _ = good_tuples[b]
                if not set(idx_a) & set(idx_b):
                    count_two += 1
                    break
            else:
                continue
            break

print(f"  P(any tuple < 0.2%):                {count_one/N_trials:.4f}")
print(f"  P(two independent tuples < 0.2%):   {count_two/N_trials:.6f}")
print(f"  SM has: K(e,mu,tau) = 0.17% AND K^-1(d,s,b) = 0.0003%")
print(f"  These are completely independent (no shared masses)")
