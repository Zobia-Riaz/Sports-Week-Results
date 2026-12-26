"""Build index.html: a web page that shows the analysis results."""
from html import escape

STUDENT = {
    "Name": "Zobia Riaz",
    "Roll No": "24",
    "Department": "Data Science",
    "Semester": "5th",
    "University": "University of Malakand",
    "Instructor": "Mr Adnan Bacha",
}
REPOSITORY = "https://github.com/Zobia-Riaz/Sports-Week-Results"

STYLE = """
body{font-family:system-ui,Segoe UI,Arial,sans-serif;margin:0;background:#f4f6fb;color:#1c2333}
header{background:#14213d;color:#fff;padding:36px 16px;text-align:center}
header h1{margin:0 0 6px} header a{color:#ffd166}
main{max-width:980px;margin:auto;padding:16px}
section{background:#fff;border-radius:12px;padding:20px;margin-bottom:16px;box-shadow:0 1px 4px #0001}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.card{background:#eef3fc;border-radius:10px;padding:14px} .card b{display:block;font-size:1.25rem}
.row{display:grid;grid-template-columns:minmax(110px,190px) 1fr 40px;gap:8px;align-items:center;margin:8px 0}
.bar{background:#257de0;height:18px;border-radius:4px}
.wrap{overflow-x:auto} table{border-collapse:collapse;width:100%}
th,td{padding:8px 10px;border-bottom:1px solid #e6e9f0;text-align:left} th{background:#eef3fc}
footer{text-align:center;color:#667;padding:20px}
"""


def table_html(table):
    """Turn a Pandas table into an HTML table with readable headings."""
    table = table.rename(columns=lambda name: name.replace("_", " ").title())
    return '<div class="wrap">' + table.to_html(index=False, border=0) + "</div>"


def bars_html(labels, values):
    """A simple bar chart made with HTML and CSS."""
    biggest = max(values)
    rows = ""
    for label, value in zip(labels, values):
        width = value / biggest * 100
        rows += (f'<div class="row"><span>{escape(str(label))}</span>'
                 f'<div><div class="bar" style="width:{width:.1f}%"></div></div><b>{value}</b></div>')
    return rows


def build_report(path, data, standings, scorers, events):
    details = "".join(f'<div class="card">{key}<b>{value}</b></div>' for key, value in STUDENT.items())
    leaders = standings[standings["rank"] == 1]["department"]
    facts = [("Results recorded", len(data)), ("Departments", data["department"].nunique()),
             ("Events", data["event"].nunique()), ("Leading department", ", ".join(leaders))]
    summary = "".join(f'<div class="card">{key}<b>{escape(str(value))}</b></div>' for key, value in facts)
    top_points = scorers["total_points"].iloc[0]

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sports Week Results</title><style>{STYLE}</style></head><body>
<header><h1>🏆 Sports Week Results</h1>
<p>Python and Pandas project · University of Malakand</p>
<p><a href="sports_week_report.pdf">Download the PDF report</a> · <a href="{REPOSITORY}">View the source code on GitHub</a></p></header>
<main>
<section><h2>Student details</h2><div class="grid">{details}</div></section>
<section><h2>Summary</h2><div class="grid">{summary}</div></section>
<section><h2>1. Department standings</h2>
{bars_html(standings["department"], standings["total_points"])}{table_html(standings)}</section>
<section><h2>2. Top scorer</h2>
<p><b>{len(scorers)}</b> player(s) share the highest score of <b>{top_points}</b> points.</p>
{table_html(scorers)}</section>
<section><h2>3. Events per department</h2>
{bars_html(events["department"], events["number_of_events"])}{table_html(events)}</section>
<section><h2>All cleaned results</h2>{table_html(data)}</section>
</main><footer>Zobia Riaz · Roll No 24 · BS Data Science, 5th Semester</footer></body></html>"""
    path.write_text(page, encoding="utf-8")
