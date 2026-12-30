"""
emergent_dimension_test.py

השאלה: האם מבנה מתאמים של יחידות U(1) מייצר מרחב בעל מימד מוגדר,
או שהמימד הוא מה שהוזן?

תכנון ישר: לא מזינים סריג. מתחילים מ-N יחידות בלי מיקומים כלל,
עם מטריצת צימוד K, ושואלים מה המימד האפקטיבי של הגיאומטריה
שמטריצת המתאמים מייצרת.

מימד אפקטיבי נמדד בשתי דרכים בלתי תלויות:
  1. גידול מספר השכנים:  N(<r) ~ r^d   ->  d = dlogN/dlogr
  2. מימד ספקטרלי מהילוך אקראי: P_return(t) ~ t^{-d_s/2}

ארבעה מקרים, מהישר ביותר לפחות:
  A. גרף שלם, צימוד אחיד      -- אין מרחב מוזן. מה יוצא?
  B. צימוד אקראי              -- אין מרחב מוזן, יש אקראיות
  C. סריג 3D                  -- ביקורת: חייב להחזיר 3
  D. סריג 2D                  -- ביקורת: חייב להחזיר 2

C ו-D הם מבחני שפיות של הכלי. A ו-B הם השאלה האמיתית.
אם A או B נותנים d ~ 3 -- זו תוצאה. אם הם נותנים d עצום או
בלתי מוגדר -- מבנה מתאמים לבדו אינו מייצר מרחב, וזו גם תוצאה.
"""

import numpy as np

rng = np.random.default_rng(0)


# ----------------------------------------------------------------------
# מטריצות צימוד
# ----------------------------------------------------------------------
def K_complete(N):
    """גרף שלם, צימוד אחיד. אין שום מבנה מרחבי מוזן."""
    K = np.ones((N, N)) / N
    np.fill_diagonal(K, 0.0)
    return K


def K_random(N, p=0.05):
    """צימוד אקראי דליל. אין מרחב, יש אקראיות."""
    A = (rng.random((N, N)) < p).astype(float)
    A = np.triu(A, 1)
    A = A + A.T
    return A


def K_lattice(L, dim):
    """סריג dim-ממדי עם תנאי שפה מחזוריים. ביקורת בלבד."""
    N = L ** dim
    idx = np.arange(N)
    coords = np.stack(np.unravel_index(idx, (L,) * dim), axis=1)
    K = np.zeros((N, N))
    for d in range(dim):
        for s in (+1, -1):
            nb = coords.copy()
            nb[:, d] = (nb[:, d] + s) % L
            j = np.ravel_multi_index(nb.T, (L,) * dim)
            K[idx, j] = 1.0
    return K


# ----------------------------------------------------------------------
# מתאמים של מודי U(1) מצומדים
# ----------------------------------------------------------------------
def correlations(K, mass2=1e-3):
    """
    יחידות פאזה מצומדות: H = (1/2) sum K_ij (phi_i - phi_j)^2 + (m^2/2) sum phi_i^2
    זהו לפלסיאן הגרף L = D - K עם רגולריזציה.
    מתאמים במצב היסוד/תרמי:  C = <phi phi> = (L + m^2)^{-1}
    """
    D = np.diag(K.sum(axis=1))
    L = D - K
    Cinv = L + mass2 * np.eye(len(K))
    C = np.linalg.inv(Cinv)
    return C


def distance_from_correlation(C):
    """
    מרחק כפונקציה יורדת של המתאם.
    d_ij = -log( C_ij / sqrt(C_ii C_jj) ) : מתאם גבוה = קרוב.
    """
    d = np.sqrt(np.diag(C))
    Cn = C / np.outer(d, d)
    Cn = np.clip(Cn, 1e-15, 1.0)
    dist = -np.log(Cn)
    np.fill_diagonal(dist, 0.0)
    return dist


# ----------------------------------------------------------------------
# מימדים אפקטיביים
# ----------------------------------------------------------------------
def dim_from_growth(dist, lo=0.15, hi=0.6):
    """N(<r) ~ r^d מתוך מטריצת המרחקים, על טווח אמצעי."""
    v = dist[np.triu_indices_from(dist, 1)]
    v = v[np.isfinite(v) & (v > 0)]
    if v.size < 50:
        return np.nan, np.nan
    rs = np.quantile(v, np.linspace(lo, hi, 25))
    counts = np.array([(v <= r).sum() for r in rs], dtype=float)
    ok = counts > 0
    if ok.sum() < 5:
        return np.nan, np.nan
    x, y = np.log(rs[ok]), np.log(counts[ok])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ss = np.sum((y - y.mean()) ** 2)
    r2 = 1 - np.sum((y - pred) ** 2) / ss if ss > 1e-30 else np.nan
    return coef[0], r2


def spectral_dimension(K, tmax=40):
    """
    d_s מהסתברות חזרה של הילוך אקראי: P(t) ~ t^{-d_s/2}.
    בלתי תלוי לחלוטין במטריצת המרחקים.
    """
    deg = K.sum(axis=1)
    deg[deg == 0] = 1.0
    P = K / deg[:, None]
    ev = np.linalg.eigvals(P).real
    ts = np.arange(4, tmax)
    Pret = np.array([np.mean(ev ** t) for t in ts])
    ok = Pret > 1e-12
    if ok.sum() < 5:
        return np.nan
    x, y = np.log(ts[ok]), np.log(Pret[ok])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return -2 * coef[0]


# ----------------------------------------------------------------------
def run(label, K, expected=None):
    C = correlations(K)
    dist = distance_from_correlation(C)
    d_growth, r2 = dim_from_growth(dist)
    d_spec = spectral_dimension(K)
    exp = f"  (צפוי {expected})" if expected is not None else ""
    print(f"  {label:26s} d_growth={d_growth:7.3f} (R2={r2:5.3f})   "
          f"d_spectral={d_spec:7.3f}{exp}")
    return d_growth, d_spec


if __name__ == "__main__":
    print("=" * 74)
    print("מבחני ביקורת: הכלי חייב להחזיר את המימד המוזן")
    print("=" * 74)
    run("סריג 2D (L=14)", K_lattice(14, 2), expected=2)
    run("סריג 3D (L=6)",  K_lattice(6, 3),  expected=3)

    print()
    print("=" * 74)
    print("השאלה האמיתית: ללא מרחב מוזן")
    print("=" * 74)
    N = 200
    run("גרף שלם, צימוד אחיד", K_complete(N))
    run("צימוד אקראי p=0.05",  K_random(N, 0.05))
    run("צימוד אקראי p=0.02",  K_random(N, 0.02))

    print()
    print("=" * 74)
    print("קריאת התוצאה:")
    print("  אם הביקורות נותנות 2 ו-3  -> הכלי תקין")
    print("  אם 'ללא מרחב' נותן d ~ 3   -> מבנה מתאמים מייצר מרחב תלת-ממדי")
    print("  אם 'ללא מרחב' נותן d עצום  -> מתאמים לבדם אינם מייצרים מרחב;")
    print("                                 המימד הוא מה שהוזן בצימוד")
    print("=" * 74)
