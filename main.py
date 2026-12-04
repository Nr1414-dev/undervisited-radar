import json, math, os, sys


def med(a):
    a = sorted(a)
    n = len(a)
    if n == 0:
        return 0.0
    m = n // 2
    return a[m] if n % 2 else (a[m-1] + a[m]) / 2


def ols(ys):
    n = len(ys)
    mx = (n - 1) / 2
    my = sum(ys) / n
    den = sum((i - mx) ** 2 for i in range(n))
    if den == 0:
        return 0.0
    return sum((i - mx) * (y - my) for i, y in enumerate(ys)) / den


def solve(snap):
    games = snap.get("games") or []
    ratios = []
    for g in games:
        if g.get("visits", 0) >= 25000:
            d = g.get("daily_visits") or []
            if len(d) >= 14:
                a = sum(d[:7])
                b = sum(d[-7:])
                if a > 0:
                    ratios.append(b / a)
    if ratios and med(ratios) < 0.89:
        return []
    scored = []
    for g in games:
        try:
            if not isinstance(g, dict):
                continue
            v = g.get("visits", 0)
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                continue
            if v < 0 or v >= 25000:
                continue
            gid = g.get("id")
            if not isinstance(gid, str) or not gid:
                continue
            d = g.get("daily_visits")
            if not isinstance(d, list) or not d:
                continue
            d = [x if isinstance(x, (int, float)) and not isinstance(x, bool)
                 else 0 for x in d]
            m14 = med(d)
            cap = max(3 * m14, m14 + 50)
            dw = [min(x, cap) for x in d]
            last7 = dw[-7:]
            m7 = med(last7)
            s = ols([math.log1p(x) for x in last7])
            s = 0.0 if s < 0 else 0.12 if s > 0.12 else s
            p30 = m7 * sum(math.exp(s * t) for t in range(1, 31))
            fv = g.get("favorites", 0) or 0
            if not isinstance(fv, (int, float)) or isinstance(fv, bool):
                fv = 0
            fv = max(0, min(fv, v))
            fav = fv / max(1, v)
            sess = g.get("avg_session_min", 0) or 0
            if not isinstance(sess, (int, float)) or isinstance(sess, bool):
                sess = 0
            sess = max(0, sess)
            q = (min(fav, 0.12) / 0.06) ** 0.5 * (min(sess, 25) / 14) ** 0.5
            q = max(0.3, min(2.0, q))
            nz = [x for x in d if x > 0]
            if nz:
                mnz = med(nz)
                mx = max(d)
                if mnz > 0:
                    r = mx / mnz
                    ix = d.index(mx)
                    post = d[ix + 1:]
                    if r > 3.5 and len(post) >= 2 and sum(post) / len(post) < 0.5 * mx:
                        q *= max(0.1, 1 - 0.2 * (r - 3.5))
            scored.append((v + p30 * q, gid))
        except Exception:
            continue
    scored.sort(key=lambda t: (-t[0], t[1]))
    return [gid for proj, gid in scored if proj >= 115000][:10]


def process(path_in, path_out):
    try:
        with open(path_in) as f:
            snap = json.load(f)
    except Exception:
        snap = {}
    try:
        ranked = solve(snap) if isinstance(snap, dict) else []
    except Exception:
        ranked = []
    parent = os.path.dirname(path_out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path_out, "w") as f:
        f.write(json.dumps({"ranked": ranked}))
    os.chmod(path_out, 0o644)


def main():
    if len(sys.argv) >= 3:
        process(sys.argv[1], sys.argv[2])
        return
    if os.path.isdir("/input") and os.listdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                process(os.path.join("/input", name),
                        os.path.join("/output", name[:-3] + ".out"))
        return
    try:
        snap = json.load(sys.stdin)
    except Exception:
        snap = {}
    try:
        ranked = solve(snap) if isinstance(snap, dict) else []
    except Exception:
        ranked = []
    sys.stdout.write(json.dumps({"ranked": ranked}) + "\n")


if __name__ == "__main__":
    main()
