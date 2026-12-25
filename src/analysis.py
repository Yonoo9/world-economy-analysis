from load_data import load_data, ROOT

CONTINENTS = {
    "Africa": "Африка", "Americas": "Америка", "Asia": "Азия",
    "Europe": "Европа", "Oceania": "Океания",
}


def average(values):
    return sum(values) / len(values)


def estimated_gdp(row):
    # ВВП на душу населения × население.
    return row["gdpPercap"] * row["pop"]


def group_average(rows, group, value):
    sums = {}
    counts = {}
    for row in rows:
        key = row[group]
        sums[key] = sums.get(key, 0) + row[value]
        counts[key] = counts.get(key, 0) + 1
    return {key: sums[key] / counts[key] for key in sums}


def group_gdp(rows, group):
    totals = {}
    for row in rows:
        key = row[group]
        totals[key] = totals.get(key, 0) + estimated_gdp(row)
    return totals


def fmt(number):
    return f"{number:,.2f}".replace(",", " ").replace(".", ",")


def analyze(rows):
    latest = max(row["year"] for row in rows)
    recent = [row for row in rows if row["year"] == latest]
    by_year = group_average(rows, "year", "gdpPercap")
    by_continent = group_gdp(recent, "continent")
    leader = max(by_continent, key=by_continent.get)
    groups = group_average(recent, "continent", "gdpPercap")
    lines = [
        f"1. Строк прочитано: {len(rows)}",
        f"2. Средний ВВП на душу по всем наблюдениям: {fmt(average([r['gdpPercap'] for r in rows]))}",
        f"3. Континент с наибольшим оценочным ВВП в {latest}: {CONTINENTS[leader]} ({fmt(by_continent[leader] / 1e12)} трлн)",
        "   Оценочный ВВП по континентам (трлн):",
    ]
    for key in sorted(by_continent):
        lines.append(f"   {CONTINENTS[key]}: {fmt(by_continent[key] / 1e12)}")
    lines.append("4. Средний ВВП на душу по годам:")
    for year in sorted(by_year):
        lines.append(f"   {year}: {fmt(by_year[year])}")
    lines.append(f"5. Сравнение Европы и Азии в {latest} (средний ВВП на душу):")
    lines.append(f"   Европа: {fmt(groups['Europe'])}; Азия: {fmt(groups['Asia'])}")
    lines.append(f"6. Средний оценочный ВВП страны в {latest}: {fmt(average([estimated_gdp(r) for r in recent]) / 1e9)} млрд")
    return lines
