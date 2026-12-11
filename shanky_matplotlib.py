import matplotlib.pyplot as plt
import numpy as np

segments = [
    "Google Search & Other",
    "Google Cloud",
    "Subscriptions & Devices",
    "YouTube Ads",
    "Google Network",
    "Other Bets",
]

# Normalized to 100.0%
fy21 = np.array([57.7, 7.5, 10.9, 11.2, 12.3, 0.4])
ttm26 = np.array([53.1, 19.8, 11.3, 9.2, 6.3, 0.3])
colors = ["#4285F4", "#34A853", "#FBBC05", "#EA4335", "#9AA0A6", "#AB47BC"]

fig, ax = plt.subplots(figsize=(10, 6), dpi=150)

# Smooth S-curve interpolation between x=0 and x=1
x = np.linspace(0, 1, 200)
ease = 3 * x**2 - 2 * x**3  # Smooth cubic step

# Stack from top (100%) to bottom (0%)
y1_top = 100.0
y2_top = 100.0

for seg, s1, s2, col in zip(segments, fy21, ttm26, colors):
    y1_bot = y1_top - s1
    y2_bot = y2_top - s2

    top_curve = y1_top + (y2_top - y1_top) * ease
    bot_curve = y1_bot + (y2_bot - y1_bot) * ease

    ax.fill_between(x, bot_curve, top_curve, color=col, alpha=0.82, edgecolor="white", linewidth=1)

    # Left & right labels
    ax.text(-0.02, (y1_top + y1_bot) / 2, f"{seg} ({s1:.1f}%)", ha="right", va="center", fontsize=9.5, fontweight="bold")
    ax.text(1.02, (y2_top + y2_bot) / 2, f"{seg} ({s2:.1f}%)", ha="left", va="center", fontsize=9.5, fontweight="bold")

    y1_top = y1_bot
    y2_top = y2_bot

ax.set_xlim(-0.42, 1.42)
ax.set_ylim(0, 100)
ax.axis("off")
ax.set_title("Alphabet Revenue Share Evolution: FY2021 vs. TTM Q3 2026", fontsize=13, fontweight="bold", pad=20)
ax.text(0, 102, "FY2021 (Pre-Gen AI)", ha="center", fontsize=10, fontweight="bold", color="#333")
ax.text(1, 102, "TTM Q3 2026 (Post-Gen AI)", ha="center", fontsize=10, fontweight="bold", color="#333")

plt.tight_layout()
plt.savefig("assets/alphabet_tapered_ribbons.png", bbox_inches="tight")
plt.show()
