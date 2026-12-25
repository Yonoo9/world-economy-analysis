from load_data import load_data, ROOT
from analysis import analyze
from numpy_analysis import numpy_analysis


def main():
    rows = load_data()
    lines = analyze(rows) + numpy_analysis(rows)
    text = "\n".join(lines) + "\n"
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(text, encoding="utf-8")
    print(text)
    from charts import create_charts
    create_charts(rows)


if __name__ == "__main__":
    main()
