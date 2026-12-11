import plotly.graph_objects as go

segments = [
    "Google Search & Other",
    "Google Cloud",
    "Subscriptions, Platforms & Devices",
    "YouTube Ads",
    "Google Network",
    "Other Bets & Hedging",
]

# Normalized to sum to exactly 100.0%
fy21 = [57.7, 7.5, 10.9, 11.2, 12.3, 0.4]
ttm26 = [53.1, 19.8, 11.3, 9.2, 6.3, 0.3]

colors = ["#4285F4", "#34A853", "#FBBC05", "#EA4335", "#9AA0A6", "#AB47BC"]

sources, targets, values, link_colors = [], [], [], []

# 1. Retained share (straight across)
for i in range(6):
    retained = min(fy21[i], ttm26[i])
    sources.append(i)
    targets.append(i + 6)
    values.append(retained)
    link_colors.append("rgba(180, 180, 180, 0.25)")

# 2. Redistributed share (from shrinking segments to growing segments)
losses = {i: round(fy21[i] - ttm26[i], 2) for i in range(6) if fy21[i] > ttm26[i]}
gains = {i: round(ttm26[i] - fy21[i], 2) for i in range(6) if ttm26[i] > fy21[i]}

for src, loss in losses.items():
    for tgt, gain in list(gains.items()):
        if loss <= 0:
            break
        if gain <= 0:
            continue
        transfer = round(min(loss, gain), 2)
        sources.append(src)
        targets.append(tgt + 6)
        values.append(transfer)
        # Highlight flows entering Google Cloud in green
        link_colors.append(
            "rgba(52, 168, 83, 0.55)" if tgt == 1 else "rgba(251, 188, 5, 0.45)"
        )
        loss = round(loss - transfer, 2)
        gains[tgt] = round(gain - transfer, 2)

labels = [f"{s} ({v}%)" for s, v in zip(segments, fy21)] + [
    f"{s} ({v}%)" for s, v in zip(segments, ttm26)
]

fig = go.Figure(
    go.Sankey(
        arrangement="snap",
        node=dict(
            pad=15,
            thickness=20,
            label=labels,
            color=colors + colors,
            x=[0.01] * 6 + [0.99] * 6,
        ),
        link=dict(source=sources, target=targets, value=values, color=link_colors),
    )
)

fig.update_layout(
    title="Alphabet Revenue Share Shift: FY2021 vs. TTM Q3 2026 (Conservation Flow)",
    font=dict(size=12),
    height=600,
)
fig.write_html("assets/alphabet_sankey_true_shift.html")
fig.show()
