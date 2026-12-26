"""Build sports_week_report.pdf with the three answers, charts and student details."""
from xml.sax.saxutils import escape

from reportlab.graphics.charts.barcharts import HorizontalBarChart
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

from html_report import STUDENT

NAVY = colors.HexColor("#14213d")
BLUE = colors.HexColor("#257de0")
LIGHT = colors.HexColor("#eef3fc")
STYLES = getSampleStyleSheet()
WIDTH = A4[0] - 4 * cm


def make_table(rows, widths):
    """A table with a coloured heading row. Long text wraps inside its cell."""
    body = STYLES["BodyText"]
    cells = [[Paragraph(f"<b>{escape(str(v))}</b>" if i == 0 else escape(str(v)), body) for v in row]
             for i, row in enumerate(rows)]
    table = Table(cells, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), LIGHT),
                               ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#d5dbe8")),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    return table


def bar_chart(labels, values):
    height = 22 * len(labels) + 20
    drawing = Drawing(WIDTH, height)
    chart = HorizontalBarChart()
    chart.x, chart.y, chart.width, chart.height = 130, 10, WIDTH - 160, height - 20
    chart.data = [list(values)[::-1]]  # reversed so the first item is on top
    chart.categoryAxis.categoryNames = list(labels)[::-1]
    chart.valueAxis.valueMin = 0
    chart.valueAxis.visible = False
    chart.bars[0].fillColor = BLUE
    chart.bars[0].strokeColor = None
    chart.barLabelFormat = "%d"
    chart.barLabels.nudge = 10
    drawing.add(chart)
    return drawing


def page_footer(canvas, doc):
    canvas.setFont("Helvetica", 8)
    canvas.drawString(2 * cm, 1.2 * cm, "Sports Week Results · Zobia Riaz · Roll No 24")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")


def build_pdf(path, data, standings, scorers, events):
    heading, normal = STYLES["Heading2"], STYLES["BodyText"]
    story = [Paragraph("Sports Week Results", STYLES["Title"]),
             Paragraph("A Python and Pandas project", STYLES["Italic"]), Spacer(1, 10),
             make_table([["Detail", "Information"]] + list(STUDENT.items()), [4 * cm, WIDTH - 4 * cm]),
             Spacer(1, 12),
             Paragraph(f"This report analyses {len(data)} results from {data['department'].nunique()} "
                       f"departments and {data['event'].nunique()} events.", normal)]

    leaders = ", ".join(standings[standings["rank"] == 1]["department"])
    rows = [["Rank", "Department", "Total points", "Average", "Entries", "1st places"]]
    for r in standings.itertuples():
        rows.append([r.rank, r.department, r.total_points, r.average_points, r.entries, r.first_places])
    story += [KeepTogether([Paragraph("1. Department standings", heading),
                            Paragraph(f"<b>{escape(leaders)}</b> leads on total points.", normal),
                            bar_chart(standings["department"], standings["total_points"])]),
              make_table(rows, [1.4 * cm, WIDTH - 11.4 * cm, 2.8 * cm, 2.4 * cm, 2 * cm, 2.8 * cm])]

    rows = [["Player", "Department", "Points", "Events played"]]
    for r in scorers.itertuples():
        rows.append([r.player, r.department, r.total_points, r.events_played])
    best = scorers["total_points"].iloc[0]
    answer = (f"<b>{escape(scorers['player'].iloc[0])}</b> is the top scorer with {best} points."
              if len(scorers) == 1 else
              f"There is no single winner: <b>{len(scorers)} players</b> are tied on {best} points.")
    story += [Paragraph("2. Top scorer", heading), Paragraph(answer, normal), Spacer(1, 6),
              make_table(rows, [4.5 * cm, WIDTH - 10 * cm, 2.5 * cm, 3 * cm])]

    rows = [["Department", "Events", "Event names"]]
    for r in events.itertuples():
        rows.append([r.department, r.number_of_events, r.events])
    story += [KeepTogether([Paragraph("3. Events per department", heading),
                            bar_chart(events["department"], events["number_of_events"])]),
              make_table(rows, [4.5 * cm, 2 * cm, WIDTH - 6.5 * cm])]

    story += [Paragraph("Method", heading),
              Paragraph("Data was loaded with read_csv, checked with head, info and describe, and cleaned "
                        "(extra spaces, data types, missing values and duplicates). Results were grouped "
                        "with groupby and sorted with sort_values. Position 1, 2 and 3 score 10, 8 and 6 "
                        "points and are labelled Winner, Runner-up and Third Place.", normal)]

    SimpleDocTemplate(str(path), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                      title="Sports Week Results", author="Zobia Riaz").build(
        story, onFirstPage=page_footer, onLaterPages=page_footer)
