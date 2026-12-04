"""Make the 1200 x 630 football desk image from the published scores (Pillow)."""
import argparse
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def make_card(source, target, regular_font, bold_font):
    with source.open(newline="", encoding="utf-8") as stream:
        games = list(csv.DictReader(stream))
    game, = [row for row in games if row["game_id"] == "2025_01_BAL_BUF"]
    deficit = int(game["away_after_q3"]) - int(game["home_after_q3"])
    if deficit <= 0 or int(game["home_final"]) - int(game["away_final"]) != 1:
        raise ValueError("The selected game no longer matches the comeback described.")
    tightened = trailing_wins = 0
    for row in games:
        q3 = int(row["home_after_q3"]) - int(row["away_after_q3"])
        final = int(row["home_final"]) - int(row["away_final"])
        if abs(q3) > 8 and abs(final) <= 8:
            tightened += 1
            trailing_wins += q3 * final < 0

    canvas = Image.new("RGB", (1200, 630), "#132a37")
    draw = ImageDraw.Draw(canvas)
    ink, paper, accent = "#132a37", "#fcf7e9", "#f5bc59"

    def label(x, y, text, size, color=paper, bold=False, anchor="la"):
        face = ImageFont.truetype(str(bold_font if bold else regular_font), size)
        draw.text((x, y), text, font=face, fill=color, anchor=anchor)

    label(54, 24, "NFL  /  WEEK 1", 23, accent, True)
    label(1146, 24, "2025 REGULAR SEASON", 23, paper, True, "ra")
    label(52, 80, f"Buffalo erased a {deficit}-point deficit.", 63, paper, True)
    draw.line((54, 187, 1146, 187), fill="#51646c", width=2)
    label(774, 202, "END OF THIRD", 20, accent, True, "ma")
    label(1044, 202, "FINAL", 20, accent, True, "ma")
    for y, name, side in [(247, "Baltimore", "away"), (332, "Buffalo", "home")]:
        label(54, y, name, 52, paper, True)
        label(774, y - 6, game[side + "_after_q3"], 60, paper, True, "ma")
        label(1044, y - 6, game[side + "_final"], 60, accent if side == "home" else paper, True, "ma")

    draw.rectangle((0, 431, 1200, 629), fill=paper)
    label(54, 451, "ACROSS THE 2025 REGULAR SEASON", 19, ink, True)
    label(54, 486, f"{tightened} games were at least 9 points apart after three and finished within 8.", 32, ink)
    label(54, 533, f"The trailing team won {trailing_wins} of them.", 32, ink, True)
    label(54, 599, "Source: nflverse play-by-play and schedules  /  Graphic: ParlayAPI", 17, ink)
    canvas.save(target, optimize=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("regular_font", type=Path)
    parser.add_argument("bold_font", type=Path)
    args = parser.parse_args()
    make_card(args.source, args.output, args.regular_font, args.bold_font)
