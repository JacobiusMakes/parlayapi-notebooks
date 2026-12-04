# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="A three becomes a two")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.function
def score_sheet():
    """Each record is a replacement snapshot. Period values are player points."""
    return {
        "First final": ("Mara Vale", True, True, (7, 6, 5, 4, 4),
                        "Harbor beat Summit in overtime. Vale scored four in the extra period."),
        "Corrected final": ("Mara Vale", True, True, (7, 6, 4, 4, 4),
                            "The scorer changed a third-quarter three to a two. This record replaces the first final."),
        "Overtime in progress": ("Mara Vale", True, False, (7, 6, 5, 4, 2),
                                 "The extra period is still underway. This snapshot has no final grade."),
        "Overtime points missing": ("Mara Vale", True, True, (7, 6, 4, 4, None),
                                    "The game is final. The provider has supplied the four regulation periods and has left the overtime field blank."),
        "Played, scored zero": ("Nell Orr", True, True, (0, 0, 0, 0, 0),
                                "Orr appeared for Harbor. The scorer credited her with zero points."),
        "Did not play": ("Inez Bell", False, True, (None,) * 5,
                         "Bell was on the roster and never entered the game. Her appearance is recorded separately from points."),
    }


@app.function
def points_lines():
    return ("0", "21", "21.5", "22", "24.5", "25", "25.5", "26")


@app.function
def review(periods, *, played, final, scope, line, side):
    """Grade a fictional points selection using the selected period scope."""
    if scope not in ("Include overtime", "Regulation only") or side not in ("Over", "Under"):
        raise ValueError("Unknown selection")
    if not played:
        return None, "Did not play"
    selected = periods[:4] if scope == "Regulation only" else periods
    if len(selected) < 4 or any(type(p) is not int or p < 0 for p in selected):
        return None, "Incomplete"
    points = sum(selected)
    if not final:
        return points, "Pending"
    if points == line:
        return points, "Push"
    wins = points > line if side == "Over" else points < line
    return points, "Win" if wins else "Loss"


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # A three becomes a two

    In a fictional women's pro basketball game, Harbor guard Mara Vale has 22 points after regulation
    and scores four in overtime. The next morning, the scorer changes a third-quarter three to a two.

    **Try it.** Start with Over 25.5 including overtime. Switch from **First final** to
    **Corrected final** and watch the result change. Then choose **Regulation only**.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    record = mo.ui.dropdown(list(score_sheet()), value="First final", label="Scoring record")
    scope = mo.ui.radio(["Include overtime", "Regulation only"], value="Include overtime", label="Period scope", inline=True)
    line = mo.ui.dropdown(list(points_lines()), value="25.5", label="Points line")
    side = mo.ui.radio(["Over", "Under"], value="Over", label="Side", inline=True)
    mo.vstack([mo.hstack([record, scope], justify="start", wrap=True),
               mo.hstack([line, side], justify="start", wrap=True)])
    return line, record, scope, side


@app.cell(hide_code=True)
def _(line, mo, record, scope, side):
    _name, _played, _final, _periods, _description = score_sheet()[record.value]
    _points, _result = review(_periods, played=_played, final=_final, scope=scope.value,
                              line=float(line.value), side=side.value)
    _values = ["—" if p is None else str(p) for p in _periods]
    _labels = ["Q1", "Q2", "Q3", "Q4", "OT"]
    _table = ("| " + " | ".join(_labels) + " |\n"
              + "| " + " | ".join(["---:"] * len(_labels)) + " |\n"
              + "| " + " | ".join(_values) + " |")
    _total = "Unavailable" if _points is None else str(_points)
    mo.vstack([mo.md(f"""
    ## {_name} · {_result}

    **{_total} points** in the selected scope · {side.value} {line.value} · {scope.value}

    {_description}

    """), mo.md(_table), mo.md("A dash means no points value was supplied for that period.")])
    return


@app.cell(hide_code=True)
def _(mo, scope, side):
    _records = score_sheet()
    _before = _records["First final"][3]
    _after = _records["Corrected final"][3]
    _rows = []
    for _threshold in points_lines():
        _selection = dict(played=True, final=True, scope=scope.value,
                          line=float(_threshold), side=side.value)
        _first = review(_before, **_selection)[1]
        _revised = review(_after, **_selection)[1]
        if _first != _revised:
            _rows.append(f"| {_threshold} | {_first} | {_revised} |")
    _header = ["| Points line | First final | Corrected final |", "| ---: | --- | --- |"]
    mo.vstack([
        mo.md("## Which grades changed?"),
        mo.md(f"For Vale, **{len(_rows)} of {len(points_lines())}** sample lines change grade "
              f"after the correction for **{side.value} · {scope.value}**. "
              "Switch the side or period scope to compare."),
        mo.md("\n".join(_header + _rows)),
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## What the report can conclude

    In this exercise a final total above an Over line or below an Under line wins. Equality is a
    push. Both scopes wait for a final game status. A missing selected period leaves the result
    incomplete, while a player who never enters has no grade. An actual provider or bookmaker
    can use different participation, correction and settlement rules.

    To see the distinction, select **Overtime points missing** and switch the period scope.
    Then compare **Played, scored zero** with **Did not play**. Orr has a recorded zero. Bell has a
    participation record and no score.

    All teams, players and records are fictional. This notebook runs entirely on the supplied
    examples. [ParlayAPI player-props checklist](https://jacobiusmakes.github.io/parlayapi-notebooks/player-props-checklist/#review-a-score-correction)
    """)
    return


if __name__ == "__main__":
    app.run()
