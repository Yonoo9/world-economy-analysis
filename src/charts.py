import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from load_data import ROOT
from analysis import group_average, group_gdp, CONTINENTS

COLORS = {
    "Africa": "#C37A46", "Americas": "#2D8585", "Asia": "#6756A5",
    "Europe": "#3D6DA6", "Oceania": "#9A6BAA",
}


def save(fig, ax, name):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def create_charts(rows):
    (ROOT / "charts").mkdir(exist_ok=True)
    latest = max(row["year"] for row in rows)
    recent = [row for row in rows if row["year"] == latest]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

    # 1. Динамика среднего ВВП на душу населения.
    grouped = group_average(rows, "year", "gdpPercap")
    years = sorted(grouped)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(years, [grouped[y] for y in years], color="#2D8585", marker="o", linewidth=2)
    ax.set(title="Средний ВВП на душу населения по годам",
           xlabel="Год", ylabel="ВВП на душу населения (межд. долл.)")
    ax.set_xticks(years[::2])
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    save(fig, ax, "by_year.png")

    # 2. Суммарный оценочный ВВП по континентам в последнем году.
    grouped = group_gdp(recent, "continent")
    keys = sorted(grouped, key=grouped.get, reverse=True)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    bars = ax.bar([CONTINENTS[key] for key in keys],
                  [grouped[key] / 1e12 for key in keys],
                  color=[COLORS[key] for key in keys])
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.set(title=f"Оценочный ВВП по континентам, {latest}",
           xlabel="Континент", ylabel="ВВП (трлн межд. долл.)")
    ax.set_ylim(0, max(grouped.values()) / 1e12 * 1.17)
    save(fig, ax, "by_continent.png")

    # 3. Распределение ВВП на душу населения.
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.hist([row["gdpPercap"] for row in recent], bins=15, color="#3D6DA6", edgecolor="white")
    ax.set(title=f"Распределение ВВП на душу населения, {latest}",
           xlabel="ВВП на душу (межд. долл.)", ylabel="Количество стран")
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    save(fig, ax, "histogram.png")

    # 4. Связь между ВВП на душу и продолжительностью жизни.
    fig, ax = plt.subplots(figsize=(9, 4.8))
    for key in COLORS:
        group = [row for row in recent if row["continent"] == key]
        ax.scatter([row["gdpPercap"] for row in group], [row["lifeExp"] for row in group],
                   label=CONTINENTS[key], color=COLORS[key], s=30, alpha=0.8)
    ax.set(title=f"ВВП на душу и ожидаемая продолжительность жизни, {latest}",
           xlabel="ВВП на душу (межд. долл.)", ylabel="Продолжительность жизни (лет)")
    ax.legend(loc="lower right", fontsize=9, frameon=False)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    save(fig, ax, "scatter.png")
