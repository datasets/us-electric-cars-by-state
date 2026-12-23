#!/usr/bin/env python3
"""Build the CSVs from the US Department of Energy's Alternative Fuels Data Center (AFDC).

Source: https://afdc.energy.gov/vehicle-registration, one HTML table per year (?year=YYYY).
The page's own year menu says which years exist. Standard library only.
Pages are saved to archive/ (one per year, replaced only when the counts change) so a build can be checked against them.
"""
import csv
import html
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://afdc.energy.gov/vehicle-registration"
UA = "DataHub (+https://datahub.io)"
FIRST = 2016
PAGE_YEAR = 2025  # last year the page's text, chart titles and state chart describe; raise it when you update them
# source heading -> our label
FUELS = {
    "Electric (EV)": "Electric",
    "Plug-In Hybrid Electric (PHEV)": "Plug-in hybrid",
    "Hybrid Electric (HEV)": "Hybrid",
    "Biodiesel": "Biodiesel",
    "Ethanol/Flex (E85)": "Flex fuel (ethanol)",
    "Compressed Natural Gas (CNG)": "Natural gas",
    "Propane": "Propane",
    "Hydrogen": "Hydrogen",
    "Methanol": "Methanol",
    "Gasoline": "Gasoline",
    "Diesel": "Diesel",
    "Unknown Fuel": "Unknown",
}
CODES = dict(p.split("=") for p in """Alabama=AL|Alaska=AK|Arizona=AZ|Arkansas=AR|California=CA|Colorado=CO|Connecticut=CT|Delaware=DE|District of Columbia=DC|Florida=FL|Georgia=GA|Hawaii=HI|Idaho=ID|Illinois=IL|Indiana=IN|Iowa=IA|Kansas=KS|Kentucky=KY|Louisiana=LA|Maine=ME|Maryland=MD|Massachusetts=MA|Michigan=MI|Minnesota=MN|Mississippi=MS|Missouri=MO|Montana=MT|Nebraska=NE|Nevada=NV|New Hampshire=NH|New Jersey=NJ|New Mexico=NM|New York=NY|North Carolina=NC|North Dakota=ND|Ohio=OH|Oklahoma=OK|Oregon=OR|Pennsylvania=PA|Rhode Island=RI|South Carolina=SC|South Dakota=SD|Tennessee=TN|Texas=TX|Utah=UT|Vermont=VT|Virginia=VA|Washington=WA|West Virginia=WV|Wisconsin=WI|Wyoming=WY""".split("|"))


def fetch(url):
    """Get a page. Retries dropped connections and server errors, never a refusal (4xx)."""
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == 4:
                raise
        except OSError:
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def parse(page, year):
    """Return {place: {fuel: count}} for one year's page."""
    tables = re.findall(r'<table id="vehicle_registration".*?</table>', page, re.S)
    assert len(tables) == 1, f"{year}: expected one registration table, found {len(tables)}"
    caption = text(re.search(r"<caption>(.*?)</caption>", tables[0], re.S).group(1))
    assert caption == f"{year} Light-Duty Vehicle Registration Counts by State and Fuel Type", f"{year}: caption is {caption!r}"
    head = [text(c) for c in re.findall(r"<th [^>]*>.*?</th>", tables[0].split("</thead>")[0], re.S)]
    assert head == ["State", *FUELS], f"{year}: columns are {head}"
    out = {}
    for row in re.findall(r"<tr>(.*?)</tr>", tables[0].split("</thead>")[1], re.S):
        cells = [text(c) for c in re.findall(r"<t[dh][^>]*>.*?</t[dh]>", row, re.S)]
        if not cells:
            continue
        assert len(cells) == len(head) and cells[0] not in out, f"{year}: bad row {cells}"
        assert all(re.fullmatch(r"\d{1,3}(,\d{3})*", c) for c in cells[1:]), f"{year}: not a number in {cells}"
        out[cells[0]] = dict(zip(FUELS.values(), (int(c.replace(",", "")) for c in cells[1:])))
    assert set(out) == set(CODES) | {"United States"}, f"{year}: places differ: {set(out) ^ (set(CODES) | {'United States'})}"
    for fuel in FUELS.values():
        states = sum(out[s][fuel] for s in CODES)
        assert states == out["United States"][fuel], f"{year} {fuel}: states add to {states}, US row says {out['United States'][fuel]}"
    return out


def pct(part, whole):
    return f"{100 * part / whole:.2f}"


def write(name, header, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "archive").mkdir(exist_ok=True)
    menu = re.search(r'<select id="year".*?</select>', fetch(URL), re.S).group(0)
    years = sorted(int(y) for y in re.findall(r'value="(\d{4})"', menu))
    assert years[0] == FIRST and years == list(range(FIRST, years[-1] + 1)) and years[-1] >= 2025, f"years are {years}"
    # stop, so nothing is committed, until someone updates the page for the new year
    assert years[-1] <= PAGE_YEAR, f"{years[-1]} is out: update README, description, chart titles, labels and the state chart, then PAGE_YEAR"
    by_state, national, by_fuel = [], [], []
    for year in years:
        page = fetch(f"{URL}?year={year}")
        table = parse(page, year)
        saved = ROOT / "archive" / f"vehicle-registration-{year}.html"
        # the page around the table changes on every request, so keep the saved copy unless the counts change
        if not saved.exists() or parse(saved.read_text(encoding="utf-8"), year) != table:
            saved.write_text(page, encoding="utf-8")
        us = table["United States"]
        us_all = sum(us.values())
        assert 250e6 < us_all < 400e6, f"{year}: US total {us_all}"
        national.append([year, us["Electric"], us["Plug-in hybrid"], us_all, pct(us["Electric"], us_all)])
        for state in sorted(CODES):
            t = table[state]
            everything = sum(t.values())
            assert t["Electric"] + t["Plug-in hybrid"] < everything
            by_state.append([year, state, CODES[state], t["Electric"], t["Plug-in hybrid"], everything,
                             pct(t["Electric"], everything), pct(t["Electric"], us["Electric"]), pct(everything, us_all)])
            by_fuel += [[year, state, CODES[state], fuel, n] for fuel, n in t.items()]
        time.sleep(1)
    assert len({(r[0], r[1]) for r in by_state}) == len(by_state) == 51 * len(years)
    write("electric-cars-by-state", ["year", "state", "state_code", "electric", "plug_in_hybrid", "all_vehicles",
                                     "electric_share_percent", "share_of_us_electric_percent", "share_of_us_vehicles_percent"], by_state)
    write("electric-cars-us", ["year", "electric", "plug_in_hybrid", "all_vehicles", "electric_share_percent"], national)
    write("vehicles-by-state-and-fuel", ["year", "state", "state_code", "fuel", "vehicles"], by_fuel)
    print(f"{years[0]}-{years[-1]}: {len(by_state)} state rows, {len(by_fuel)} state-fuel rows")


if __name__ == "__main__":
    main()
