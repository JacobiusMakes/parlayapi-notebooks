"""Render the scorecard's newsroom graphic from the published CSV."""
import csv
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

groups = [
    ("Favorite covered", "Covered", "#1d675b"),
    ("Favorite won by less", "Won by less", "#96500f"),
    ("Push", "Push", "#53546a"),
    ("Underdog won", "Upset", "#39578d"),
]


def draw(csv_path, output):
    with csv_path.open() as f:
        games = list(csv.DictReader(f))
    assert [int(g["season"]) for g in games] == list(range(1999, 2026))
    totals = Counter(g["result_group"] for g in games)
    assert set(totals) == {g[0] for g in groups}
    colors = {name: color for name, _, color in groups}
    labels = {name: label for name, label, _ in groups}
    wins = sum(int(g["favorite_margin"]) > 0 for g in games)
    figure, ax = plt.subplots(figsize=(11.4, 6.4))
    figure.subplots_adjust(0, 0, 1, 1)
    figure.patch.set_facecolor("#faf9f4")
    ax.set(xlim=(0, 114), ylim=(0, 64))
    ax.axis("off")
    def label(x, y, text, size, **kwargs):
        ax.text(x, y, text, fontsize=size, fontname="DejaVu Sans", va="center", **kwargs)

    ink = "#1a3037"
    label(4, 59.6, "SUPER BOWL   /   NFL SEASONS 1999–2025", 11, color="#395560", weight="bold")
    label(4, 53.2, f"The favorite won {wins} games and covered {totals['Favorite covered']}.",
          28, color=ink, weight="bold")
    label(4, 48, "Each tile shows the season and the result against the spread listed by nflverse.", 12, color=ink)
    for i, (name, _, color) in enumerate(groups):
        x = [4, 32, 62, 80][i]
        ax.add_patch(Rectangle((x, 41.3), 1, 2.3, color=color))
        label(x + 2, 42.4, f"{totals[name]}  {name}", 11, color=ink, weight="bold")
    for index, game in enumerate(games):
        row, col = divmod(index, 9)
        x, y = 4 + col * 11.9, 29.9 - row * 9
        group = game["result_group"]
        ax.add_patch(Rectangle((x, y), 11.05, 7.9, color=colors[group], linewidth=0))
        label(x + 1, y + 5.2, game["season"], 14, color="white", weight="bold")
        label(x + 1, y + 2.3, labels[group], 10, color="white")
    label(4, 7.3, "Won by less = the favorite won by fewer points than the line. Push = its winning margin exactly matched.", 10, color=ink)
    label(4, 3.6, "Data from nflverse schedules (CC BY 4.0). Analysis and graphic by ParlayAPI. One game per season.", 9, color="#395560")
    figure.savefig(output, dpi=150, facecolor=figure.get_facecolor(), metadata={"Software": "Matplotlib"})
    plt.close(figure)


if __name__ == "__main__":
    draw(Path(sys.argv[1]), Path(sys.argv[2]))
