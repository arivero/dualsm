#!/usr/bin/env python3
"""Exact checks of the R and F selection rule proposed in DualSM issue 21.

Electric SU(3) with light flavours (u, c, d, s, b), quarks P_i and antiquarks C_i.
Scalar charges 3R(P), 3R(C), F(P), F(C) are those of the issue table; R(W)=2, F(W)=0,
and electric charge is an exact global symmetry. Singlets X_ij pair with 21 mesons
M_ij = P_i C_j (all but M_su, M_sd, M_ss, M_sb); Y_j (j = u, d, s) pair with the
tilded baryons C_c C_b C_j. Their charges are fixed by those terms.

The script enumerates every gauge-invariant monomial in singlets (degree one),
mesons (two) and baryons (three) with total charges (R, F, Q) = (2, 0, 0).
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations

FL = "ucdsb"
R3P = dict(zip(FL, [1, 1, 1, 4, 1]))
R3C = dict(zip(FL, [2, -1, 2, 2, -1]))
FP = dict(zip(FL, [0, 3, -3, 3, -6]))
FC = dict(zip(FL, [2, 6, 2, -4, -3]))
QP = dict(zip(FL, [Fr(2, 3), Fr(2, 3), Fr(-1, 3), Fr(-1, 3), Fr(-1, 3)]))
P = {i: (Fr(R3P[i], 3), FP[i], QP[i]) for i in FL}
C = {i: (Fr(R3C[i], 3), FC[i], -QP[i]) for i in FL}
W = (Fr(2), 0, Fr(0))


def add(*xs):
    return tuple(sum(x[k] for x in xs) for k in range(3))


def partner(x):
    return (2 - x[0], -x[1], -x[2])


def name(*flavours):
    return "".join(sorted(flavours, key=FL.index))


# SU(3)^2 R: gluino 3 + (1/2) sum (R_i - 1) = 0 over ten fundamentals, i.e. sum R = 4.
assert sum(P[i][0] + C[i][0] for i in FL) == 4
assert sum(P[i][1] + C[i][1] for i in FL) == 0
assert sum(P[i][2] + C[i][2] for i in FL) == 0

MES = {f"M{i}{j}": add(P[i], C[j]) for i in FL for j in FL}
BAR = {f"B{name(*t)}": add(*[P[x] for x in t]) for t in combinations(FL, 3)}
BART = {f"Bt{name(*t)}": add(*[C[x] for x in t]) for t in combinations(FL, 3)}
ACTIVE = ["Msu", "Msd", "Mss", "Msb"]
SING = {"X" + k[1:]: partner(v) for k, v in MES.items() if k not in ACTIVE}
for j in "uds":
    SING["Y" + j] = partner(BART["Bt" + name("c", "b", j)])
PAIRED = {"M" + k[1:] for k in SING if k[0] == "X"}
MASSIVE = set(k for k in SING if k[0] == "X") | PAIRED

assert len(SING) == 24 and len(set(MES.values())) == 25
signs = Counter((v[2] > 0) - (v[2] < 0) for v in SING.values())
assert signs == Counter({0: 12, 1: 6, -1: 6})
assert [MES[k][1] for k in ACTIVE[:3]] == [5, 5, -1]
assert [SING["Y" + j][1] for j in "uds"] == [-5, -5, 1]
assert [SING["Y" + j][2] for j in "uds"] == [1, 0, 0]
assert all(add(SING["Y" + j], MES["Ms" + j])[0] == 4 for j in "uds")


def enumerate_terms(objects, maxdeg):
    out = {}

    def rec(start, deg, acc, charge):
        if acc and charge == W:
            out.setdefault(deg, []).append(tuple(acc))
        for n in range(start, len(objects)):
            key, val, d = objects[n]
            if deg + d <= maxdeg:
                rec(n, deg + d, acc + [key], add(charge, val) if acc else val)

    rec(0, 0, [], (0, 0, 0))
    return out


ALL = ([(k, v, 1) for k, v in SING.items()] + [(k, v, 2) for k, v in MES.items()]
       + [(k, v, 3) for k, v in {**BAR, **BART}.items()])
terms = enumerate_terms(ALL, 6)
low = sorted(terms[3] + terms[4])
xm = [t for t in low if len(t) == 2 and t[0][0] == "X" and t[1][0] == "M"]
other = sorted("*".join(t) for t in low if t not in xm)
assert len(xm) == 21 and all(t[0][1:] == t[1][1:] for t in xm)
assert other == sorted(["Buds", "Bcsb", "Btuds", "Yu*Btucb", "Yd*Btcdb", "Ys*Btcsb",
                        "Msb*Msb"])
print("Degree <= 4: 21 X M terms,", ", ".join(other))

# First higher operators.
classes = Counter()
for d in (5, 6):
    for t in terms[d]:
        kinds = "".join(sorted(k[0] if k[:2] != "Bt" else "T" for k in t))
        classes[(d, kinds)] += 1
        assert any(k in MASSIVE for k in t)
print("Degree 5 and 6 classes:", dict(classes))
assert len(terms[5]) == 48 and len(terms[6]) == 6

# Leading tree-level elimination of the massive X-M pairs: W_eff = -sum J_ij K_ij / m_ij,
# J linear in the paired meson, K linear in X, no other massive field.
def linear_in(t, prefix):
    hits = [k for k in t if k in MASSIVE]
    return hits[0][1:] if len(hits) == 1 and hits[0][0] == prefix else None


J = {linear_in(t, "M"): t for d in (5, 6) for t in terms[d] if linear_in(t, "M")}
K = {linear_in(t, "X"): t for d in (5, 6) for t in terms[d] if linear_in(t, "X")}
induced = sorted(set(J) & set(K))
print("J K pairs through degree 6:", {ij: (J[ij], K[ij]) for ij in induced})
assert induced == ["cu", "dd"]

# Operators of the fields that survive the massive-pair elimination.
LIGHT = ([(k, v, 1) for k, v in SING.items() if k[0] == "Y"]
         + [(k, MES[k], 2) for k in ACTIVE] + [(k, v, 3) for k, v in {**BAR, **BART}.items()])
light = enumerate_terms(LIGHT, 12)
print("Light-field degrees and counts:", {d: len(v) for d, v in sorted(light.items())})
assert {d: len(v) for d, v in light.items()} == {3: 3, 4: 4, 8: 3, 9: 4, 12: 8}
deg8 = sorted("*".join(t) for t in light[8])
print("Degree 8:", deg8)
assert deg8 == ["Msb*Btucb*Btdsb", "Msb*Btudb*Btcsb", "Msb*Btusb*Btcdb"]

# Magnetic images. An electric baryon maps to C_5 times the complementary pair of magnetic
# doublets. Massive magnetic doublets: q_u, q_d (h_2), q_c, q_b (h_1), qt_c, qt_b (h~).
# Massive singlets: M_sb (M_sb^2) and the X-M pairs.
MAG_MASSIVE = {"q_u", "q_d", "q_c", "q_b", "qt_c", "qt_b"}


def image(key):
    if key.startswith("Bt"):
        return ["qt_" + f for f in FL if f not in key[2:]]
    if key.startswith("B"):
        return ["q_" + f for f in FL if f not in key[1:]]
    return [key]


for d in (8, 9, 12):
    for t in light[d]:
        fields = [x for k in t for x in image(k)]
        heavy = sum(x in MAG_MASSIVE or x == "Msb" for x in fields)
        assert heavy >= 2, t
print("Every light-field operator through degree 12 is at least quadratic in massive fields")
print("All selection-rule checks pass")
