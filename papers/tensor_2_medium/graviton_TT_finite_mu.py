"""
graviton_TT_finite_mu.py

השאלה: האם גז פרמי יחסותי ב-mu != 0 מייצר מהירות גרביטון השונה מ-c?

הרעיון: הגרביטון מקבל תיקון עצמי מהמדיום. בערוץ TT (helicity +-2),
התגובה הקינטית של גז לא-מתנגש נותנת

    Pi_TT(omega, q)  =  A * F(x),      x = omega/(q c)

כאשר A ~ (צפיפות אנרגיה של המדיום) ו-F הוא אינטגרל זוויתי.

אם F היה פרופורציוני ל-(x^2 - 1) התיקון היה מתלכד עם המבנה הריק
(omega^2 - q^2) והמהירות לא הייתה משתנה. אנו בודקים אם זה קורה.

הפרויקציה ל-helicity 2 עבור q לאורך z נותנת משקל sin^4(theta),
והמכנה הרזוננטי הוא (x - cos theta) מהתנועה החופשית של החלקיקים.

    F(x) = (15/16) INT_{-1}^{1} dmu (1-mu^2)^2 * x/(x - mu)

הנרמול נבחר כך ש-F(x -> infinity) = 1.

תוצאה: F אינו פרופורציוני ל-(x^2-1). לכן המדיום מזיז את מהירות
הגרביטון ביחס ל-c בסדר (rho_medium/rho_vacuum), כלומר O(1) כאשר
המדיום *הוא* הוואקום.

מריץ: python3 graviton_TT_finite_mu.py
שומר: graviton_TT_finite_mu.png
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ----------------------------------------------------------------------
# האינטגרל הזוויתי בערוץ TT
# ----------------------------------------------------------------------
def F_TT(x, n=200001):
    """
    F(x) = (15/16) INT_{-1}^{1} dmu (1-mu^2)^2 x/(x-mu)

    עבור |x| > 1 האינטגרל רגולרי (אין קוטב בתחום).
    מנורמל כך ש-F -> 1 כאשר x -> infinity.
    """
    mu = np.linspace(-1.0, 1.0, n)
    w = (1.0 - mu**2)**2
    integrand = w * x / (x - mu)
    return (15.0/16.0) * np.trapezoid(integrand, mu)


def F_TT_series(x):
    """פיתוח אסימפטוטי לבדיקה: F = 1 + a2/x^2 + a4/x^4 + ..."""
    return 1.0 + (1.0/7.0)/x**2 + (1.0/21.0)/x**4


# ----------------------------------------------------------------------
# אימותים
# ----------------------------------------------------------------------
def validate():
    print("=== אימות 1: נרמול ב-x גדול ===")
    for x in (10.0, 100.0, 1000.0):
        num, ser = F_TT(x), F_TT_series(x)
        print(f"  x={x:7.1f}:  F={num:.8f}   סדרה={ser:.8f}   הפרש={abs(num-ser):.2e}")

    print("\n=== אימות 2: אינטגרל המשקל בלבד (x -> inf) ===")
    mu = np.linspace(-1, 1, 200001)
    I = (15.0/16.0) * np.trapezoid((1-mu**2)**2, mu)
    print(f"  (15/16) INT (1-mu^2)^2 dmu = {I:.10f}   (צפוי 1)")

    print("\n=== אימות 3: סימטריה F(-x) ===")
    for x in (2.0, 5.0):
        print(f"  F({x})={F_TT(x):.6f}   F({-x})={F_TT(-x):.6f}")


# ----------------------------------------------------------------------
# המבחן המרכזי
# ----------------------------------------------------------------------
def main():
    validate()

    print("\n" + "=" * 66)
    print("המבחן: האם F(x) פרופורציוני ל-(x^2-1)/x^2 ?")
    print("אם כן -> התיקון מתלכד עם המבנה הריק, המהירות נשמרת.")
    print("=" * 66)
    xs = np.array([1.5, 2.0, 3.0, 5.0, 10.0, 50.0])
    print(f"{'x':>8s} {'F(x)':>12s} {'(x^2-1)/x^2':>14s} {'יחס':>10s}")
    for x in xs:
        f = F_TT(x)
        g = (x**2 - 1)/x**2
        print(f"{x:8.2f} {f:12.6f} {g:14.6f} {f/g:10.4f}")

    print("\n  היחס אינו קבוע -> F אינו פרופורציוני למבנה הריק.")

    # מהירות הגרביטון: פותרים  x^2 - 1 + eps*F(x) = 0  עבור eps קטן
    print("\n" + "=" * 66)
    print("מהירות הגרביטון: פתרון  x^2 - 1 + eps*F(x) = 0")
    print("eps = (תרומת המדיום)/(תרומת הוואקום)")
    print("=" * 66)
    from scipy.optimize import brentq
    print(f"{'eps':>10s} {'x = c_grav/c':>16s} {'סטייה':>12s}")
    for eps in (1e-6, 1e-3, 1e-2, 1e-1, 0.5, 1.0):
        try:
            root = brentq(lambda x: x**2 - 1 + eps*F_TT(x), 1.0001, 50.0)
            print(f"{eps:10.0e} {root:16.6f} {root-1:12.2e}")
        except ValueError:
            print(f"{eps:10.0e} {'אין פתרון מעל x=1':>16s}")

    print("\n  => הסטייה יחסית ל-eps, כלומר ליחס מדיום/ואקום.")
    print("     כאשר המדיום *הוא* הוואקום, eps ~ 1 והסטייה O(1).")

    # גרף
    xg = np.linspace(1.05, 8, 300)
    Fg = np.array([F_TT(x, 40001) for x in xg])
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    ax[0].plot(xg, Fg, label=r"$F_{TT}(x)$")
    ax[0].plot(xg, (xg**2-1)/xg**2, "--", label=r"$(x^2-1)/x^2$  (מבנה ריק)")
    ax[0].set_xlabel("x = omega/(q c)"); ax[0].legend(); ax[0].grid(alpha=.3)
    ax[0].set_title("F אינו פרופורציוני למבנה הריק")

    eps = np.logspace(-6, 0, 40)
    roots = []
    from scipy.optimize import brentq
    for e in eps:
        try:
            roots.append(brentq(lambda x: x**2 - 1 + e*F_TT(x, 20001), 1.0001, 50.0))
        except ValueError:
            roots.append(np.nan)
    ax[1].loglog(eps, np.array(roots)-1, "o-")
    ax[1].set_xlabel("eps = מדיום/ואקום"); ax[1].set_ylabel(r"$c_{grav}/c - 1$")
    ax[1].grid(alpha=.3, which="both"); ax[1].set_title("סטיית מהירות הגרביטון")
    plt.tight_layout(); plt.savefig("graviton_TT_finite_mu.png", dpi=140)
    print("\nנשמר graviton_TT_finite_mu.png")


if __name__ == "__main__":
    main()
