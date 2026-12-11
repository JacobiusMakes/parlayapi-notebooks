"""Compare two fictional moneyline CSV rows in Streamlit."""

import base64
import csv
import io
from decimal import Decimal, InvalidOperation
from fractions import Fraction


def decimal_return(raw_price, odds_format):
    """Return the exact gross return per unit staked for this declared format."""
    if odds_format not in {"american", "decimal"}:
        raise ValueError("The price needs a declared American or decimal format.")
    try:
        price = Decimal(raw_price)
    except InvalidOperation:
        raise ValueError("The price must be a finite number.") from None
    if not price.is_finite():
        raise ValueError("The price must be a finite number.")
    if odds_format == "decimal":
        if price <= 1:
            raise ValueError("A decimal quote must exceed 1 in this exercise.")
        return Fraction(price)
    if abs(price) < 100:
        raise ValueError("An American quote must be +100 or higher, or −100 or lower.")
    price = Fraction(price)
    return 1 + (price / 100 if price > 0 else 100 / abs(price))


def quoted_csv(second_format, second_price):
    return (
        "book,event_id,selection_id,odds_format,price\n"
        "North,game-17,owls-win,american,+150\n"
        f"South,game-17,owls-win,{second_format},{second_price}\n"
    )


def display_return(value):
    return f"{float(value):,.4f}".rstrip("0").rstrip(".")


def main():
    import streamlit as st

    st.set_page_config(page_title="Do these moneylines match?")
    st.title("Do these moneylines match?")
    st.write(
        "North quotes the Harbor Owls at +150 to win a basketball game. South sends 150 in its CSV. "
        "Both fictional books priced the same team to win the same game at the same instant."
    )
    selected = st.radio("Format recorded by South", ["Missing", "American", "Decimal"], horizontal=True)
    raw = st.selectbox("Price recorded by South", ["150", "2.50", "-110", "0"])
    declared = {"Missing": "", "American": "american", "Decimal": "decimal"}[selected]
    sample = quoted_csv(declared, raw)
    reference, other = csv.DictReader(io.StringIO(sample))
    baseline = decimal_return(reference["price"], reference["odds_format"])
    try:
        normalized = decimal_return(other["price"], other["odds_format"])
    except ValueError as error:
        st.subheader("Comparison unavailable")
        st.write(str(error))
        if not declared and raw == "150":
            st.write(
                "Try American, then Decimal. The digits stay the same. "
                "The return for one unit staked changes from 2.5 to 150."
            )
    else:
        st.subheader("The prices match" if normalized == baseline else "The prices differ")
        st.table([
            {"Book": reference["book"], "Recorded price": reference["price"],
             "Format": reference["odds_format"], "Gross return per unit": display_return(baseline)},
            {"Book": other["book"], "Recorded price": other["price"],
             "Format": other["odds_format"], "Gross return per unit": display_return(normalized)},
        ])
        st.caption("Returns on a win include the stake. The table rounds to four decimal places.")
        st.markdown(
            "[Create a ParlayAPI account for your own comparison]"
            "(https://parlay-api.com/signup?utm_source=pycafe&utm_medium=interactive_demo&utm_campaign=moneyline_csv_formats)"
        )
    st.code(sample.rstrip(), language="text")
    encoded = base64.b64encode(sample.encode("utf-8")).decode("ascii")
    st.markdown(
        f'<a href="data:text/csv;base64,{encoded}" download="owls-quotes.csv">Download these fictional quotes</a>',
        unsafe_allow_html=True,
    )
    st.markdown("[See how two actual Atlanta moneylines changed](https://jacobiusmakes.github.io/parlayapi-notebooks/atlanta-moneyline-favorite/)")


if __name__ == "__main__":
    main()
