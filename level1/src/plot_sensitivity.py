"""Draw portable SVG figures from the sensitivity results using the standard library."""

from html import escape
import json

from model import LEVEL, read_csv
from run_level1 import RESULTS
from vector_pdf import VectorPDF


def main():
    config = json.loads((LEVEL / "config" / "scenarios.json").read_text())
    rows = read_csv(RESULTS / "sensitivity_results.csv")
    strengths = config["sensitivity"]["strengths"]
    taus = config["sensitivity"]["taus"]
    # Hold the preference parameters fixed so each cell has one interpretation.
    baseline = config["baseline"]
    cells = {(r["scenario"], int(r["mechanism"]), float(r["strength"]), float(r["tau"])): r
             for r in rows if r["valuation"] == baseline["valuation"]
             and float(r["discount"]) == baseline["lambda"] and float(r["eta"]) == baseline["eta"]}
    destination = LEVEL / "figures"
    destination.mkdir(exist_ok=True)
    for mode in ("utility_difference", "preferred_action"):
        width, height = 1000, 920
        pdf = VectorPDF(width, height)
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
               '<rect width="100%" height="100%" fill="white"/>',
               '<g font-family="Arial, sans-serif" fill="#172033">']

        def label(x, y, text, size=13, anchor="start"):
            svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{escape(str(text))}</text>')
            pdf.text(x, y, text, size, anchor)

        label(30, 32, "Level 1 sensitivity: " + mode.replace("_", " "), 23)
        label(30, 55, f'Empirical values, lambda = {baseline["lambda"]}, eta = {baseline["eta"]}. Rows show tau, columns show strength.')
        for row_index, scenario in enumerate(config["scenarios"]):
            for col_index, mechanism in enumerate((2019, 2027)):
                x0, y0 = 77 + col_index*495, 115 + row_index*265
                label(x0, y0-18, f'{scenario["name"]} / {mechanism}', 15)
                for j, s in enumerate(strengths):
                    label(x0 + j*65 + 30, y0, f"{s:.3g}", 12, "middle")
                for i, tau in enumerate(taus):
                    y = y0 + 10 + i*38
                    label(x0-7, y+23, f"{tau:.2f}", 12, "end")
                    for j, s in enumerate(strengths):
                        item = cells[scenario["name"], mechanism, s, tau]
                        value = float(item["utility_difference"])
                        action = item["preferred_action"]
                        # Colors encode the sign, with intensity increasing for
                        # larger absolute differences in the utility figure.
                        if mode == "preferred_action":
                            color = {"C": "#b7d9ef", "T": "#f6be95", "indifferent": "#e1e5ea"}[action]
                            text = {"C": "C", "T": "T", "indifferent": "="}[action]
                        else:
                            strength = min(abs(value)/5, 1) * .75
                            base = (70, 150, 207) if value < 0 else (234, 125, 65)
                            rgb = tuple(round(255*(1-strength) + c*strength) for c in base)
                            color = "#%02x%02x%02x" % rgb
                            text = f"{value:.2f}"
                        x = x0+j*65
                        svg.append(f'<rect x="{x}" y="{y}" width="60" height="35" rx="3" fill="{color}"/>')
                        pdf.rectangle(x, y, 60, 35, color)
                        label(x+30, y+22, text, 12, "middle")
        label(30, 910, "C = compete, T = tank, = = indifferent. Utility differences are in win equivalents.", 12)
        svg.append('</g></svg>')
        (destination / f"{mode}.svg").write_text("\n".join(svg), encoding="utf-8")
        pdf.save(destination / f"{mode}.pdf")


if __name__ == "__main__":
    main()
