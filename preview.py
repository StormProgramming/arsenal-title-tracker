"""Draw the link preview image (1200x630) from the current results."""
import json, re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = json.loads(re.search(r"const H=(\{.*?\});", open("index.html").read()).group(1))
pts, total = [], 0
for m in json.load(open("data.json"))["played"]:
    total += m["pts"]
    pts.append(total)
n, x = len(pts), list(range(1, 39))

fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor="#f2f3f7")
fig.text(.05, .89, "Will Arsenal win the league?", fontsize=34, weight="bold", color="#111827")
fig.text(.05, .815, f"{total} points after {n} games", fontsize=20, color="#6b7280")
ax = fig.add_axes([.07, .09, .88, .66])
top = max(105, total + 6)
ax.fill_between(x, H["hi"], top, color="#fff0cc", lw=0)
ax.plot(x, H["hi"], color="#d97706", lw=3, label="Champions only")
ax.plot(x, H["lo"], color="#9ca3af", lw=3, ls="--", label="Forget it")
ax.plot(x[:n], pts, color="#e11d48", lw=6, marker="o", ms=8, label="Arsenal")
ax.set(xlim=(1, 38), ylim=(0, top))
ax.tick_params(length=0, labelsize=14, colors="#6b7280")
for s in ax.spines.values():
    s.set_visible(False)
ax.legend(loc="lower right", frameon=False, fontsize=16)
fig.savefig(sys.argv[1], facecolor=fig.get_facecolor())
