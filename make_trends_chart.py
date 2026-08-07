import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY   = "#1A2744"
COPPER = "#C48259"
TINT   = "#D4C5B5"
CHAR   = "#3A3A3A"
MID    = "#2E3D5F"

# ===== SHARED CHART STYLE (must stay identical in make_charts.py) =====
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':10,'text.color':CHAR,
  'axes.edgecolor':'#C9C4BA','axes.labelcolor':CHAR,'xtick.color':CHAR,'ytick.color':CHAR})
FIGSIZE=(7.4,3.125); DPI=170
LBL=10   # data labels (numbers on bars / lines)
KEY=10   # legend / key text
TICK=10  # x-axis category labels
AX=9     # x-axis titles
BEN=9    # benchmark annotations
MARGINS=dict(left=0.04,right=0.96,top=0.86,bottom=0.24)
# =====================================================================

# ===== New Deal Activity (value bars + deal-count line) =====
months = ["Jan-26", "Feb-26", "Mar-26", "Apr-26", "May-26", "Jun-26"]
value  = [1544117, 1363260, 981970, 834814, 775203, 833988]   # $ created
count  = [59, 46, 30, 35, 25, 32]                              # deals created

fig, ax1 = plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)

# Bars: value of deals created (left axis)
bars = ax1.bar(months, value, width=0.62, color=NAVY, zorder=2, label="Value of Deals Created")
ax1.set_yticks([])
ax1.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
ax1.set_ylim(0, max(value) * 1.24)

# value labels above bars
for b, v in zip(bars, value):
    ax1.text(b.get_x() + b.get_width() / 2, v + max(value) * 0.02,
             "$%.2fM" % (v / 1e6), ha="center", va="bottom",
             fontsize=LBL, color=NAVY, fontweight="bold")

# Line: number of deals created (right axis)
ax2 = ax1.twinx()
ax2.plot(months, count, color=COPPER, linewidth=2.6, marker="o",
         markersize=7, markerfacecolor=COPPER, markeredgecolor="white",
         markeredgewidth=1.2, zorder=5, label="Deals Created (#)")
ax2.set_yticks([])
ax2.set_ylim(0, max(count) * 1.30)

# deal-count data labels, placed just below each line marker
for i, c in enumerate(count):
    ax2.annotate(str(c), (i, c), textcoords="offset points", xytext=(0, -13),
                 ha="center", va="top", fontsize=LBL, color=COPPER, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9),
                 zorder=6)

for spine in ["top", "left", "right"]:
    ax1.spines[spine].set_visible(False)
    ax2.spines[spine].set_visible(False)
ax1.spines["bottom"].set_color(TINT)

# combined legend
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc="upper center", frameon=False,
           fontsize=KEY, ncol=2, bbox_to_anchor=(0.5, -0.16),
           handlelength=2.4, columnspacing=2.6)

plt.savefig("chart_trends.png", dpi=DPI, facecolor="white")
plt.close()
print("saved chart_trends.png")

# ===== Total Open Pipeline backlog (series starts June 2026) =====
bl_months = ["Jun-26"]
bl_vals = [3751030]
bl_counts = [84]
figb, axb = plt.subplots(figsize=FIGSIZE)
figb.subplots_adjust(**MARGINS)
bpos = list(range(len(bl_months)))
bbars = axb.bar(bpos, bl_vals, width=0.7, color=NAVY, zorder=2)
axb.set_xlim(-1.5, 1.5)
axb.set_ylim(0, max(bl_vals) * 1.24)
axb.set_yticks([])
axb.set_xticks(bpos)
axb.set_xticklabels(bl_months)
axb.tick_params(axis="x", length=0, labelsize=TICK)
for b, v, c in zip(bbars, bl_vals, bl_counts):
    axb.text(b.get_x() + b.get_width() / 2, v + max(bl_vals) * 0.02,
             "$%.2fM" % (v / 1e6), ha="center", va="bottom",
             fontsize=LBL, color=NAVY, fontweight="bold")
    axb.text(b.get_x() + b.get_width() / 2, v * 0.95, "%d active deals" % c,
             ha="center", va="top", fontsize=LBL, color="white", fontweight="bold")
for spine in ["top", "left", "right"]:
    axb.spines[spine].set_visible(False)
axb.spines["bottom"].set_color(TINT)
plt.savefig("chart_backlog.png", dpi=DPI, facecolor="white")
plt.close()
print("saved chart_backlog.png")

# ===== Average Deal Size per month (create-date based, Jan–Jun 2026) =====
avg_months = ["Jan-26", "Feb-26", "Mar-26", "Apr-26", "May-26", "Jun-26"]
avg_vals = [value[i] / count[i] for i in range(6)]   # value ÷ count per month
figc, axc = plt.subplots(figsize=FIGSIZE)
figc.subplots_adjust(**MARGINS)
cbars = axc.bar(avg_months, avg_vals, width=0.6, color=NAVY, zorder=3)
axc.set_ylim(0, max(avg_vals) * 1.22)
axc.set_yticks([])
axc.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
for b, v in zip(cbars, avg_vals):
    axc.text(b.get_x() + b.get_width() / 2, v + max(avg_vals) * 0.02,
             "$%.1fK" % (v / 1000), ha="center", va="bottom",
             fontsize=LBL, color=NAVY, fontweight="bold")
for spine in ["top", "left", "right"]:
    axc.spines[spine].set_visible(False)
axc.spines["bottom"].set_color(TINT)
plt.savefig("chart_avgdeal.png", dpi=DPI, facecolor="white")
plt.close()
print("saved chart_avgdeal.png")

# ===== Closed Won / Closed Lost activity (resolution-date, Jan–Jun 2026) =====
MONTHS6 = ["Jan-26", "Feb-26", "Mar-26", "Apr-26", "May-26", "Jun-26"]

def activity_chart(fname, vals, cnts, vlabel, clabel):
    fig, ax1 = plt.subplots(figsize=FIGSIZE)
    fig.subplots_adjust(**MARGINS)
    bars = ax1.bar(MONTHS6, vals, width=0.62, color=NAVY, zorder=2, label=vlabel)
    ax1.set_yticks([])
    ax1.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
    ax1.set_ylim(0, max(vals) / 0.42)   # bars + $ labels stay in the bottom ~45%
    for b, v in zip(bars, vals):
        lbl = ("$%.2fM" % (v / 1e6)) if v >= 1e6 else ("$%.0fK" % (v / 1000))
        ax1.text(b.get_x() + b.get_width() / 2, v + max(vals) * 0.02,
                 lbl, ha="center", va="bottom",
                 fontsize=LBL, color=NAVY, fontweight="bold")
    ax2 = ax1.twinx()
    ax2.plot(MONTHS6, cnts, color=COPPER, linewidth=2.6, marker="o", markersize=7,
             markerfacecolor=COPPER, markeredgecolor="white", markeredgewidth=1.2,
             zorder=5, label=clabel)
    ax2.set_yticks([])
    # map the count line into an upper band (~0.55–0.85) so it clears the bars and $ labels
    cmin, cmax = min(cnts), max(cnts)
    rng = ((cmax - cmin) or 1) / 0.30
    lo = cmin - 0.55 * rng
    ax2.set_ylim(lo, lo + rng)
    for i, c in enumerate(cnts):
        ax2.annotate(str(c), (i, c), textcoords="offset points", xytext=(0, 10),
                     ha="center", va="bottom", fontsize=LBL, color=COPPER, fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9),
                     zorder=6)
    for spine in ["top", "left", "right"]:
        ax1.spines[spine].set_visible(False)
        ax2.spines[spine].set_visible(False)
    ax1.spines["bottom"].set_color(TINT)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper center", frameon=False, fontsize=KEY, ncol=2,
               bbox_to_anchor=(0.5, -0.16), handlelength=2.4, columnspacing=2.6)
    plt.savefig(fname, dpi=DPI, facecolor="white")
    plt.close()
    print("saved", fname)

def avg_chart(fname, avgs):
    fig, ax = plt.subplots(figsize=FIGSIZE)
    fig.subplots_adjust(**MARGINS)
    bars = ax.bar(MONTHS6, avgs, width=0.6, color=NAVY, zorder=3)
    ax.set_ylim(0, max(avgs) * 1.22)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
    for b, v in zip(bars, avgs):
        ax.text(b.get_x() + b.get_width() / 2, v + max(avgs) * 0.02,
                "$%.1fK" % (v / 1000), ha="center", va="bottom",
                fontsize=LBL, color=NAVY, fontweight="bold")
    for spine in ["top", "left", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(TINT)
    plt.savefig(fname, dpi=DPI, facecolor="white")
    plt.close()
    print("saved", fname)

won_val = [280428.67, 767540.11, 422940.31, 636787.51, 710773.33, 375411.03]
won_cnt = [17, 18, 21, 21, 22, 14]
lost_val = [520097.11, 623223.88, 199503.71, 749308.41, 385474.64, 75000.0]
lost_cnt = [23, 16, 9, 22, 13, 1]

activity_chart("chart_won_activity.png", won_val, won_cnt, "Closed Won ($)", "Closed Won (#)")
avg_chart("chart_won_avg.png", [won_val[i] / won_cnt[i] for i in range(6)])
activity_chart("chart_lost_activity.png", lost_val, lost_cnt, "Closed Lost ($)", "Closed Lost (#)")
avg_chart("chart_lost_avg.png", [lost_val[i] / lost_cnt[i] for i in range(6)])

stalled_val = [534536.44, 580857.57, 184999.79, 451862.24, 1825603.67, 442262.75]
stalled_cnt = [19, 11, 8, 14, 44, 20]

activity_chart("chart_stalled_activity.png", stalled_val, stalled_cnt, "Stalled ($)", "Stalled (#)")
avg_chart("chart_stalled_avg.png", [stalled_val[i] / stalled_cnt[i] for i in range(6)])

# ===== Close Rate & Adjusted Win Rate monthly bars (resolution-date, Jan–Jun 2026) =====
def pct_chart(fname, vals, ymax):
    fig, ax = plt.subplots(figsize=FIGSIZE)
    fig.subplots_adjust(**MARGINS)
    bars = ax.bar(MONTHS6, vals, width=0.6, color=NAVY, zorder=3)
    ax.set_ylim(0, ymax)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + ymax * 0.02,
                "%d%%" % v, ha="center", va="bottom",
                fontsize=LBL, color=NAVY, fontweight="bold")
    for spine in ["top", "left", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(TINT)
    plt.savefig(fname, dpi=DPI, facecolor="white")
    plt.close()
    print("saved", fname)

pct_chart("chart_close_resolution.png", [10, 11, 13, 15, 25, 17], 32)
pct_chart("chart_awr_resolution.png", [29, 40, 55, 37, 28, 40], 66)

# ===== Average Sales Cycle (won deals, days create->close, Jan-Jun 2026) =====
cycle_vals = [44, 68, 38, 52, 99, 49]
figcy, axcy = plt.subplots(figsize=FIGSIZE)
figcy.subplots_adjust(**MARGINS)
cybars = axcy.bar(MONTHS6, cycle_vals, width=0.6, color=NAVY, zorder=3)
axcy.set_ylim(0, max(cycle_vals) * 1.22)
axcy.set_yticks([])
axcy.tick_params(axis="x", colors=CHAR, labelsize=TICK, length=0)
for b, v in zip(cybars, cycle_vals):
    axcy.text(b.get_x() + b.get_width() / 2, v + max(cycle_vals) * 0.02,
              "%d" % v, ha="center", va="bottom", fontsize=LBL, color=NAVY, fontweight="bold")
for s in ["top", "left", "right"]:
    axcy.spines[s].set_visible(False)
axcy.spines["bottom"].set_color(TINT)
plt.savefig("chart_cycle.png", dpi=DPI, facecolor="white")
plt.close()
print("saved chart_cycle.png")

# ===== Average Open Deal Age (single bar, seeds forward, Jun-26) =====
figage, axage = plt.subplots(figsize=FIGSIZE)
figage.subplots_adjust(**MARGINS)
abars = axage.bar([0], [107], width=0.7, color=NAVY, zorder=2)
axage.set_xlim(-1.5, 1.5)
axage.set_ylim(0, 107 * 1.24)
axage.set_yticks([])
axage.set_xticks([0])
axage.set_xticklabels(["Jun-26"])
axage.tick_params(axis="x", length=0, labelsize=TICK)
for b, v in zip(abars, [107]):
    axage.text(b.get_x() + b.get_width() / 2, v + 107 * 0.02,
               "%d days" % v, ha="center", va="bottom", fontsize=LBL, color=NAVY, fontweight="bold")
for s in ["top", "left", "right"]:
    axage.spines[s].set_visible(False)
axage.spines["bottom"].set_color(TINT)
plt.savefig("chart_openage.png", dpi=DPI, facecolor="white")
plt.close()
print("saved chart_openage.png")
