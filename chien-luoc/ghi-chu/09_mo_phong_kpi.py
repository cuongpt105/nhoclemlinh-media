"""
09_mo_phong_kpi.py  -  KPI simulation behind 09_phan_bien_va_ke_hoach_kpi.md
Run: python3 09_mo_phong_kpi.py      (needs numpy; about 1 minute)

Inputs: the 23 Reels and the daily table in 00_boi_canh.md (transcribed below).
Method (Monte Carlo, 200,000 runs per scenario, fixed seed):
  1. Each new Reel is a "hit" (>= 6,000 organic plays) with probability h, otherwise "base".
     Hit size is resampled from the page's own hits, base size from the page's own non-hits,
     each multiplied by lognormal jitter (sigma 0.3, mean 1).
     No Reel on this page ended between 2,364 and 6,700 organic plays, so the two groups are cleanly separated.
  2. Two pools, because the page's history is entangled with ads:
       Pool A = all 23 Reels as labelled by Insights (6 hits, top 72,822).
       Pool B = the 19 Reels with zero ad plays (4 hits, top 19,446).
  3. Only plays that arrive before the window closes are counted: share = 1 - exp(-age_days / 2.8)
     (about 30% in 24 h, 66% in 72 h, 92% in 7 days; Instagram benchmark shape, not measured on this page).
  4. Old catalogue tail: +3,000 plays (73 organic 3-second views a day in 14-19 Dec / 0.43 * 20 days).
  5. Follows = manual baseline per posting day (triangular 3 / 8 / 18, drawn once per run)
             + view-driven follows (1.5 per 1,000 organic plays, sd 0.35; silent clips times U(0.3, 0.9))
             - unfollows (Poisson 40 in 20 days).
Everything about silent clips (hit rate, base multiplier, follow multiplier) is an assumption.
"""
import numpy as np

# posted_utc, plays, organic, ads, length_s, avg_watch_s, completion_pct, follows, reactions
REELS = [
 ("12-06 06:46", 7744, 7738, 0, 24, 18.2, 43, 18, 79), ("12-06 13:05", 76727, 72822, 3856, 24, 20.6, 45, 142, 672),
 ("12-07 02:08", 1032, 1030, 0, 24, 10.5, 16, 1, 31), ("12-08 15:13", 21019, 14829, 6179, 24, 15.3, 37, 21, 75),
 ("12-09 00:44", 507, 504, 0, 24, 8.8, 14, 1, 10), ("12-10 03:06", 33214, 947, 32238, 28, 19.9, 26, 1, 95),
 ("12-12 01:45", 8682, 559, 8063, 60, 24.7, 12, 0, 101), ("12-12 04:18", 2364, 2363, 0, 30, 13.7, 26, 2, 35),
 ("12-12 13:42", 503, 500, 0, 30, 10.0, 13, 1, 20), ("12-13 08:33", 380, 376, 0, 28, 8.9, 11, 0, 13),
 ("12-13 13:04", 878, 875, 0, 30, 10.2, 13, 3, 30), ("12-20 03:56", 429, 427, 0, 30, 8.4, 8, 0, 27),
 ("12-20 10:28", 1331, 1327, 0, 28, 12.6, 14, 1, 45), ("12-21 13:27", 1814, 1811, 0, 30, 14.9, 22, 1, 42),
 ("12-22 00:34", 19447, 19446, 0, 30, 24.3, 39, 9, 104), ("12-23 00:36", 6851, 6843, 0, 30, 15.7, 25, 5, 90),
 ("12-23 13:19", 486, 483, 0, 30, 10.2, 10, 0, 29), ("12-24 13:21", 1074, 1073, 0, 30, 11.3, 17, 0, 25),
 ("12-25 02:00", 6703, 6701, 0, 30, 15.3, 27, 10, 54), ("12-25 23:31", 569, 566, 0, 30, 10.4, 15, 0, 18),
 ("12-26 14:53", 1801, 1800, 0, 30, 15.1, 27, 3, 19), ("12-27 13:53", 282, 280, 0, 30, 7.0, 8, 0, 11),
 ("12-28 02:35", 245, 245, 0, 16, 5.1, 9, 0, 3),
]
org = np.array([r[2] for r in REELS], float); ads = np.array([r[3] for r in REELS], float)
POOL = {
 "A": dict(hits=org[org >= 6000], base=org[org < 6000], beta=(6.5, 17.5)),                         # 6 of 23
 "B": dict(hits=org[(org >= 6000) & (ads == 0)], base=org[(org < 6000) & (ads == 0)], beta=(4.5, 15.5)),  # 4 of 19
}
N = 200_000; SIG = 0.3; TAU = 2.8; BACKCAT = 3000.0
rng = np.random.default_rng(20261228)

def jit(shape): return np.exp(rng.normal(-SIG**2 / 2, SIG, shape))
def accr(t, end, tau): return 1 - np.exp(-np.maximum(end - np.asarray(t, float), 0) / tau)

def plays(pool, n, h, base_mult=1.0, pareto=False):
    """n x N lifetime organic plays"""
    if n == 0: return np.zeros((0, N))
    h = np.broadcast_to(h, (N,)); is_hit = rng.random((n, N)) < h
    if pareto:   # Pareto tail above 6,000 fitted to the 6 hits (alpha 1.18), capped at 3 million
        hv = np.minimum(6000 * (1 - rng.random((n, N))) ** (-1 / 1.18), 3e6)
    else:
        hv = rng.choice(POOL[pool]["hits"], (n, N)) * jit((n, N))
    bv = rng.choice(POOL[pool]["base"], (n, N)) * jit((n, N)) * base_mult
    return np.where(is_hit, hv, bv)

def trial(pool, dlg_days, sil_days, h_s, b_s, m=(0.3, 0.9), h_d=None, tau=TAU, manual=(3, 8, 18), phi_mean=1.5, drop_top=False):
    hd = rng.beta(*POOL[pool]["beta"], N) if h_d is None else np.full(N, h_d)
    td = np.array(dlg_days, float) + 20 / 24          # dialogue posts at 20:00
    ts = np.array(sil_days, float)                    # silent post times given as day + fraction
    if drop_top:
        keep = POOL[pool]["hits"]; POOL[pool]["hits"] = keep[keep < 50000]
    vd = (plays(pool, len(td), hd) * accr(td, 20.0, tau)[:, None]).sum(0)
    vs = (plays(pool, len(ts), h_s, b_s) * accr(ts, 20.0, tau)[:, None]).sum(0)
    if drop_top: POOL[pool]["hits"] = keep
    views = vd + vs + BACKCAT
    post_days = len(set([int(x) for x in dlg_days] + [int(x) for x in sil_days]))
    M = rng.triangular(*manual, N)
    man = rng.poisson(M * post_days + 2.8 * (20 - post_days))
    phi = np.clip(rng.normal(phi_mean, 0.35, N), 0.6, 4.0)
    gross = man + rng.poisson(phi * vd / 1000 + phi * rng.uniform(*m, N) * vs / 1000)
    net = gross - rng.poisson(40, N)
    return dict(views=views, gross=gross, net=net, n=len(td) + len(ts))

def line(name, o):
    v = np.percentile(o["views"], [10, 50, 90]); f = np.percentile(o["net"], [10, 50, 90])
    print(f"| {name} | {o['n']} | {v[1]:,.0f} | {v[0]:,.0f} to {v[2]:,.0f} | {np.mean(o['views'] >= 1e5) * 100:.1f}% | "
          f"{f[1]:.0f} | {f[0]:.0f} to {f[2]:.0f} | {np.mean(o['net'] >= 500) * 100:.1f}% |")

SPREAD = [0, 4, 8, 12, 16]          # approved: 29/12, 2/1, 6/1, 10/1, 14/1
FRONT = [0, 3, 6, 9, 12]            # proposed: 29/12, 1/1, 4/1, 7/1, 10/1
T = 20 / 24
SIL6 = [d + T for d in (1, 3, 6, 9, 11, 14)]
SIL10 = [d + T for d in (1, 2, 4, 5, 7, 8, 10, 11, 13, 14)]
SIL10s = [d + T for d in (1, 2, 3, 5, 6, 7, 9, 10, 11, 13)]
SIL13 = [d + T for d in (1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 15, 16, 17)]
SIL26 = sorted(SIL13 + [d - T + 11.75 / 24 for d in SIL13])     # second clip at 11:45 the same day

if __name__ == "__main__":
    print("Pool A hits", sorted(POOL["A"]["hits"].astype(int)), "mean", round(POOL["A"]["hits"].mean()), "| base mean", round(POOL["A"]["base"].mean()), "median", np.median(POOL["A"]["base"]))
    print("Pool B hits", sorted(POOL["B"]["hits"].astype(int)), "mean", round(POOL["B"]["hits"].mean()), "| base mean", round(POOL["B"]["base"].mean()), "median", np.median(POOL["B"]["base"]))
    hdr = "| Scenario | Reels | Views median | Views P10 to P90 | P(views >= 100k) | Net follows median | Net follows P10 to P90 | P(net follows >= 500) |\n|---|---|---|---|---|---|---|---|"
    res = {}
    for pool in ("A", "B"):
        print(f"\n### Pool {pool}\n{hdr}")
        res[pool, "S1"] = trial(pool, SPREAD, [], 0, 1); line("S1 dialogue only, approved dates", res[pool, "S1"])
        res[pool, "S2"] = trial(pool, SPREAD, SIL6, 0.10, 1.0); line("S2 approved dates + 6 silent (hit 10%)", res[pool, "S2"])
        res[pool, "S3"] = trial(pool, FRONT, SIL10, 0.02, 0.6); line("S3 front-loaded + 10 silent, flop (hit 2%, base x0.6)", res[pool, "S3"])
        res[pool, "S4"] = trial(pool, FRONT, SIL10, 0.12, 1.0); line("S4 front-loaded + 10 silent, weak (hit 12%)", res[pool, "S4"])
        res[pool, "S4s"] = trial(pool, SPREAD, SIL10s, 0.12, 1.0); line("S4s same as S4 but approved (spread) dates", res[pool, "S4s"])
        res[pool, "S5"] = trial(pool, FRONT, SIL13, 0.25, 1.3, m=(0.6, 1.0)); line("S5 front-loaded + 13 silent, good (hit 25%, base x1.3)", res[pool, "S5"])
        res[pool, "S6"] = trial(pool, FRONT, SIL26, 0.08, 0.8); line("S6 volume: 26 silent, diluted (hit 8%, base x0.8)", res[pool, "S6"])
        res[pool, "S7"] = trial(pool, FRONT, SIL26, POOL[pool]["beta"][0] / sum(POOL[pool]["beta"]), 1.0, m=(0.6, 1.0)); line("S7 volume: 26 silent as good as dialogue history", res[pool, "S7"])

    print("\n### Blended belief (silent prior: 35% flop S3, 45% weak S4, 20% good S5)")
    for wA in (0.25, 0.35, 0.50):
        u = rng.random(N); v = rng.random(N)
        def pick(k):
            a = np.where(v < 0.35, res["A", "S3"][k], np.where(v < 0.80, res["A", "S4"][k], res["A", "S5"][k]))
            b = np.where(v < 0.35, res["B", "S3"][k], np.where(v < 0.80, res["B", "S4"][k], res["B", "S5"][k]))
            return np.where(u < wA, a, b)
        vw, nt = pick("views"), pick("net")
        print(f"weight on pool A {wA:.2f}: views median {np.median(vw):,.0f}, P10 to P90 {np.percentile(vw, 10):,.0f} to {np.percentile(vw, 90):,.0f}, "
              f"P(>=100k) {np.mean(vw >= 1e5) * 100:.1f}%, P(>=50k) {np.mean(vw >= 5e4) * 100:.1f}% | net follows median {np.median(nt):.0f}, "
              f"P10 to P90 {np.percentile(nt, 10):.0f} to {np.percentile(nt, 90):.0f}, P(>=500) {np.mean(nt >= 500) * 100:.1f}%, P(>=250) {np.mean(nt >= 250) * 100:.1f}%")

    print(f"\n### Sensitivity around S4, pool A (one input changed at a time)\n{hdr}")
    b = dict(pool="A", dlg_days=FRONT, sil_days=SIL10, h_s=0.12, b_s=1.0)
    def s(name, **kw):
        a = dict(b); a.update(kw); line(name, trial(**a))
    s("baseline S4"); s("no Reel above 50k possible (top hit removed)", drop_top=True)
    s("dialogue hit rate 10%", h_d=0.10); s("dialogue hit rate 40%", h_d=0.40)
    s("silent hit rate 2%", h_s=0.02); s("silent hit rate 25%", h_s=0.25)
    s("silent base x0.6", b_s=0.6); s("silent base x2.0", b_s=2.0)
    s("6 silent clips", sil_days=SIL6); s("13 silent clips", sil_days=SIL13); s("26 silent clips, same quality", sil_days=SIL26)
    s("plays arrive faster (tau 1.5 d)", tau=1.5); s("plays arrive slower (tau 5 d)", tau=5.0)
    s("manual follows 3 per posting day", manual=(2.9, 3, 3.1)); s("manual follows 15 per posting day", manual=(14.9, 15, 15.1))
    s("view-driven follows 2.4 per 1,000 plays (invites new and working)", phi_mean=2.4)
    s("2.4 per 1,000 and 15 manual per day", phi_mean=2.4, manual=(14.9, 15, 15.1))

    print("\n### Three-month goal: 2,000,000 views and 10,000 followers by 2027-03-06 (68 days from 29/12)")
    def three_month(pool, pareto):
        u = rng.random(N); hd = rng.beta(*POOL[pool]["beta"], N)
        def pl(n, h, bm, t): return (plays(pool, n, h, bm, pareto) * accr(t, 68.0, TAU)[:, None]).sum(0) if n else 0
        vd = pl(5, hd, 1.0, np.array(FRONT) + T) + pl(24, hd, 1.0, 23 + np.arange(24) * 1.9)        # 24 new dialogue Reels from 21/1
        vs = np.where(u < 0.35, pl(10, 0.02, 0.6, np.array(SIL10)),                                  # flop: silent stops after the trial
             np.where(u < 0.80, pl(10, 0.12, 1.0, np.array(SIL10)) + pl(24, 0.12, 1.0, 21 + np.arange(24) * 1.95),
                                pl(13, 0.25, 1.3, np.array(SIL13)) + pl(38, 0.25, 1.3, 21 + np.arange(38) * 1.23)))
        views = 194082 + vd + vs + 170 * 68
        M = rng.triangular(3, 8, 18, N); phi = np.clip(rng.normal(1.5, 0.35, N), 0.6, 4)
        foll = 497 + (rng.poisson(M * 68) + rng.poisson(phi * vd / 1000 + phi * rng.uniform(0.3, 0.9, N) * vs / 1000)) * (1 - 0.084)
        foll_hi = 497 + (rng.poisson(M * 68) + rng.poisson(3.75 * (vd + vs) / 1000)) * (1 - 0.084)
        print(f"pool {pool}{' + Pareto tail' if pareto else ''}: total views median {np.median(views):,.0f}, P10 to P90 {np.percentile(views, 10):,.0f} to {np.percentile(views, 90):,.0f}, "
              f"P(>=2M) {np.mean(views >= 2e6) * 100:.2f}%, P(>=1M) {np.mean(views >= 1e6) * 100:.1f}% | followers median {np.median(foll):,.0f}, "
              f"P10 to P90 {np.percentile(foll, 10):,.0f} to {np.percentile(foll, 90):,.0f}, P(>=10k) {np.mean(foll >= 1e4) * 100:.2f}%, P(>=2k) {np.mean(foll >= 2000) * 100:.1f}% "
              f"| at 3.75 follows per 1,000 plays: median {np.median(foll_hi):,.0f}, P(>=10k) {np.mean(foll_hi >= 1e4) * 100:.2f}%")
    three_month("A", False); three_month("A", True); three_month("B", False)

    print("\n### What decides the views target (S4, pool A)")
    hd = rng.beta(6.5, 17.5, N); td = np.array(FRONT) + T; ts = np.array(SIL10)
    pd_ = plays("A", 5, hd) ; ps_ = plays("A", 10, 0.12)
    views = (pd_ * accr(td, 20.0, TAU)[:, None]).sum(0) + (ps_ * accr(ts, 20.0, TAU)[:, None]).sum(0) + BACKCAT
    big = ((pd_ > 50000).sum(0) + (ps_ > 50000).sum(0)) > 0
    nh = (pd_ >= 5000).sum(0) + (ps_ >= 5000).sum(0)
    print(f"runs with at least one Reel above 50k: {big.mean() * 100:.1f}% | P(>=100k | such a Reel) {np.mean(views[big] >= 1e5) * 100:.1f}% | "
          f"P(>=100k | none) {np.mean(views[~big] >= 1e5) * 100:.1f}% | share of successful runs that contain one: {np.mean(big[views >= 1e5]) * 100:.1f}%")
    print(f"P(at least one hit among 15 Reels) {np.mean(nh >= 1) * 100:.1f}%, median hits {np.median(nh):.0f}")
