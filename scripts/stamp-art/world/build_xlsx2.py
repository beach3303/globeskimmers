import json, os, sys, shutil
from collections import defaultdict, Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1
REPO = "/Users/lobster/Developer/globeskimmers"; COUNTRIES = W1.COUNTRIES
rows = json.load(open(f"{S}/world-rows2.json"))
keep = [r for r in rows if not r["art"]]; drawn = [r for r in rows if r["art"]]
by_cc = defaultdict(list); drawn_cc = Counter(); inapp_cc = Counter(); need_cc = Counter()
for r in keep:
    by_cc[r["cc"]].append(r); (inapp_cc if r["source"] == "In the app today" else need_cc)[r["cc"]] += 1
for r in drawn: drawn_cc[r["cc"]] += 1
H_FILL = PatternFill("solid", fgColor="0F766E"); H2_FILL = PatternFill("solid", fgColor="9A3412"); H_FONT = Font(bold=True, color="FFFFFF")
TITLE = Font(bold=True, size=15); NOTE = Font(italic=True, color="555555", size=9); GREEN = PatternFill("solid", fgColor="DCFCE7")
WRAP = Alignment(wrap_text=True, vertical="top")
def header(ws, row, col, labels, fill):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=lab); c.font = H_FONT; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical="center")
def widths(ws, spec):
    for col, w in spec.items(): ws.column_dimensions[col].width = w
wb = openpyxl.Workbook(); prog = wb.active; prog.title = "Progress"; meta = {}
CCOLS = ["Rank", "Country / territory", "Sub-region", "Visitors (millions)", "Year", "Basis / note", "Places to draw", "…in the app today", "…need a database row", "Already drawn (on the server)", "Places ✓", "Done %", "All stamps done ✓"]
PCOLS = ["Country rank", "Country", "Tier", "Source", "#", "Place", "Where", "Category", "File name for the stamp", "Done ✓"]
P0 = 15   # places block starts at column O
for continent, cs in COUNTRIES.items():
    ws = wb.create_sheet(continent); ranked = sorted(cs, key=lambda x: -x[3])
    ws.cell(row=1, column=1, value=f"{continent} · countries ranked by international visitors, with every stamp still to draw").font = TITLE
    ws.cell(row=2, column=1, value="Left: the ranking (tick 'All stamps done ✓' when a whole country is finished). Right: every place to draw — the curated favorites plus every place the app can already stamp today (world-famous, national and regional tiers from the GlobeSkimmers database) — with the exact file name the app looks for; tick 'Done ✓' per place. Source 'In the app today' = the stamp works the moment the file is uploaded; 'Needs a database row' = Claude adds the row from the art batch. Places that already have a stamp on the server were removed (count per country; names on the 'Already drawn' sheet).").font = NOTE
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=24); ws.cell(row=2, column=1).alignment = WRAP; ws.row_dimensions[2].height = 54
    header(ws, 4, 1, CCOLS, H_FILL); header(ws, 4, P0, PCOLS, H2_FILL); ws.row_dimensions[4].height = 32
    pr = 5
    for rank, (country, cc, *_r) in enumerate(ranked, 1):
        for r in by_cc.get(cc, []):
            vals = [rank, country, r["tier"], r["source"], r["n"], r["name"], r["where"], r["category"], r["file"], None]
            for i, v in enumerate(vals):
                c = ws.cell(row=pr, column=P0 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i in (5, 6)))
                if i == 8: c.font = Font(name="Menlo", size=9)
            pr += 1
    pend = max(pr - 1, 5); cr = 5; crow = {}
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(ranked, 1):
        vals = [rank, country, sub, arr, year, ("approx. · " if approx else "") + basis, len(by_cc.get(cc, [])), inapp_cc.get(cc, 0), need_cc.get(cc, 0), drawn_cc.get(cc, 0),
                f'=COUNTIFS($P$5:$P${pend},$B{cr},$X$5:$X${pend},"✓")+COUNTIFS($P$5:$P${pend},$B{cr},$X$5:$X${pend},"x")', f'=IF(G{cr}=0,"",K{cr}/G{cr})', None]
        for i, v in enumerate(vals):
            c = ws.cell(row=cr, column=1 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i == 5))
            if i == 3: c.number_format = "0.0#"
            if i == 11: c.number_format = "0%"
        crow[country] = cr; cr += 1
    cend = cr - 1
    dv = DataValidation(type="list", formula1='"✓,x"', allow_blank=True); dv.errorStyle = "information"; ws.add_data_validation(dv); dv.add(f"M5:M{cend}"); dv.add(f"X5:X{pend}")
    ws.conditional_formatting.add(f"A5:M{cend}", FormulaRule(formula=['OR($M5="✓",$M5="x")'], fill=GREEN))
    ws.conditional_formatting.add(f"O5:X{pend}", FormulaRule(formula=['OR($X5="✓",$X5="x")'], fill=GREEN))
    ws.freeze_panes = "A5"; ws.auto_filter.ref = f"O4:X{pend}"
    widths(ws, {"A": 6, "B": 22, "C": 16, "D": 11, "E": 7, "F": 44, "G": 9, "H": 10, "I": 10, "J": 11, "K": 9, "L": 8, "M": 11, "N": 3,
                "O": 8, "P": 20, "Q": 16, "R": 20, "S": 6, "T": 36, "U": 22, "V": 14, "W": 40, "X": 9})
    meta[continent] = dict(cend=cend, pend=pend, crow=crow)
# ---- Already drawn ----
ad = wb.create_sheet("Already drawn")
ad.cell(row=1, column=1, value=f"Already drawn · {len(drawn)} places in the lists that already have a stamp on the server (left out of the continent sheets)").font = TITLE
ad.cell(row=2, column=1, value="Checked against the app's stamp-art store on 2026-11-15 (every file-name variant). The full inventory of uploaded files is on the 'Uploaded stamps' sheet.").font = NOTE
header(ad, 4, 1, ["Continent", "Country", "Tier", "Place", "Where", "File on the server"], H_FILL)
for i, r in enumerate(sorted(drawn, key=lambda r: (list(COUNTRIES).index(r["continent"]), r["rank"], r["n"])), 5):
    for j, v in enumerate([r["continent"], r["country"], r["tier"], r["name"], r["where"], r["art"]]):
        c = ad.cell(row=i, column=1 + j, value=v)
        if j == 5: c.font = Font(name="Menlo", size=9)
ad.freeze_panes = "A5"; ad.auto_filter.ref = f"A4:F{4 + len(drawn)}"; widths(ad, {"A": 14, "B": 20, "C": 16, "D": 34, "E": 22, "F": 40})
# ---- Uploaded stamps ----
inv = json.load(open(f"{S}/uploaded-inventory.json")); up = wb.create_sheet("Uploaded stamps")
live = [i for i in inv if i["file"]]; missing = [i for i in inv if not i["file"]]
up.cell(row=1, column=1, value=f"Uploaded stamps · {len(live)} stamp files on the server (the 1,000 icon set, the 63 US national parks, other uploads)").font = TITLE
up.cell(row=2, column=1, value=f"Every file name was checked live on the app's stamp-art store on 2026-11-15. 'Live check' says yes when the file exists; the {len(missing)} rows marked missing are in the 1,000 list but have no file (held back, e.g. trademarked names) and still need a stamp.").font = NOTE
up.merge_cells(start_row=2, start_column=1, end_row=2, end_column=8); up.cell(row=2, column=1).alignment = WRAP; up.row_dimensions[2].height = 30
header(up, 4, 1, ["#", "Place", "City / where", "Country", "Set", "List no.", "File on the server", "Live check 2026-11-15"], H_FILL)
order = {"1,000 icon set": 0, "US national parks": 1, "other upload": 2}
for k, i in enumerate(sorted(inv, key=lambda i: (order[i["set"]], i["n"] or 0, i["country"], i["name"])), 1):
    for j, v in enumerate([k, i["name"], i["where"], i["country"], i["set"], i["n"], i["file"] or "", "yes" if i["file"] else "missing"]):
        c = up.cell(row=4 + k, column=1 + j, value=v)
        if j == 6: c.font = Font(name="Menlo", size=9)
        if j == 7 and not i["file"]: c.font = Font(color="9F1239", bold=True)
up.freeze_panes = "A5"; up.auto_filter.ref = f"A4:H{4 + len(inv)}"; widths(up, {"A": 6, "B": 36, "C": 24, "D": 20, "E": 16, "F": 8, "G": 40, "H": 12})
# ---- Progress ----
prog.cell(row=1, column=1, value="GlobeSkimmers · World stamp tracker").font = TITLE
tips = ["One sheet per continent. Countries are ranked by international visitors (latest full year published). Under each ranking, every place to draw: the curated favorites plus every place the app can already stamp today, by tier (World-famous → National → Regional).",
        "To tick a place: click its 'Done ✓' cell and pick ✓ from the dropdown (typing ✓ or x works too). Tick 'All stamps done ✓' on the ranking when a whole country is finished. Rows turn green and the counts here follow.",
        "Source 'In the app today' means the stamp exists in the app and only lacks art: upload the file and it shows. 'Needs a database row' means Claude adds the place to the database from the art batch.",
        "Places that already have a stamp on the server were removed from the lists and sit on 'Already drawn'; the full inventory of uploaded files is on 'Uploaded stamps'.",
        "Suggested order inside a country: the World-famous tier, then National favorites, then Regional. The file name column is the only thing that has to be exact.",
        f"Built 2026-11-15 · {len(keep)} places to draw across {sum(len(v) for v in COUNTRIES.values())} countries and territories · {len(drawn)} already drawn · database export of 2026-09-28."]
for i, t in enumerate(tips, 2):
    c = prog.cell(row=i, column=1, value=t); c.font = NOTE; prog.merge_cells(start_row=i, start_column=1, end_row=i, end_column=10)
r0 = 9; header(prog, r0, 1, ["Continent", "Countries", "Countries ✓", "Places to draw", "Places ✓", "Done %", "Already drawn"], H_FILL); r = r0 + 1
for continent in COUNTRIES:
    m = meta[continent]; q = f"'{continent}'"
    vals = [continent, f"=COUNTA({q}!$B$5:$B${m['cend']})", f'=COUNTIF({q}!$M$5:$M${m["cend"]},"✓")+COUNTIF({q}!$M$5:$M${m["cend"]},"x")', f"=COUNTA({q}!$T$5:$T${m['pend']})",
            f'=COUNTIF({q}!$X$5:$X${m["pend"]},"✓")+COUNTIF({q}!$X$5:$X${m["pend"]},"x")', f'=IF(D{r}=0,"",E{r}/D{r})', sum(drawn_cc.get(cc, 0) for (_, cc, *_r) in COUNTRIES[continent])]
    for i, v in enumerate(vals):
        c = prog.cell(row=r, column=1 + i, value=v)
        if i == 5: c.number_format = "0%"
    r += 1
tot = r; prog.cell(row=tot, column=1, value="World").font = Font(bold=True)
for col in "BCDEG": prog[f"{col}{tot}"] = f"=SUM({col}{r0+1}:{col}{tot-1})"; prog[f"{col}{tot}"].font = Font(bold=True)
prog[f"F{tot}"] = f'=IF(D{tot}=0,"",E{tot}/D{tot})'; prog[f"F{tot}"].number_format = "0%"; prog[f"F{tot}"].font = Font(bold=True)
r = tot + 3; header(prog, r, 1, ["Continent", "Rank", "Country / territory", "Visitors (millions)", "Year", "Places to draw", "Places ✓", "Done %", "Already drawn", "All stamps done ✓ (tick on the continent sheet)"], H2_FILL); r += 1; first = r
for continent, cs in COUNTRIES.items():
    m = meta[continent]; q = f"'{continent}'"
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(sorted(cs, key=lambda x: -x[3]), 1):
        cr = m["crow"][country]
        vals = [continent, rank, country, arr, year, f"={q}!G{cr}", f"={q}!K{cr}", f'=IF(F{r}=0,"",G{r}/F{r})', f"={q}!J{cr}", f'=IF({q}!M{cr}="","",{q}!M{cr})']
        for i, v in enumerate(vals):
            c = prog.cell(row=r, column=1 + i, value=v)
            if i == 3: c.number_format = "0.0#"
            if i == 7: c.number_format = "0%"
        r += 1
prog.conditional_formatting.add(f"A{first}:J{r-1}", FormulaRule(formula=[f'OR($J{first}="✓",$J{first}="x")'], fill=GREEN))
prog.freeze_panes = f"A{r0+1}"; widths(prog, {"A": 16, "B": 10, "C": 24, "D": 14, "E": 9, "F": 14, "G": 10, "H": 9, "I": 13, "J": 20})
out = os.path.expanduser("~/Desktop/Globeskimmers-World-Stamp-Tracker.xlsx"); wb.save(out); shutil.copy(out, f"{REPO}/Claude outputs/Globeskimmers-World-Stamp-Tracker.xlsx")
print("saved", out, os.path.getsize(out), "bytes | to draw:", len(keep), "| already drawn:", len(drawn))
for continent in COUNTRIES:
    cs = COUNTRIES[continent]; print(f"  {continent}: {sum(len(by_cc.get(cc,[])) for (_,cc,*_r) in cs)} to draw ({sum(inapp_cc.get(cc,0) for (_,cc,*_r) in cs)} in the app, {sum(need_cc.get(cc,0) for (_,cc,*_r) in cs)} need rows), {sum(drawn_cc.get(cc,0) for (_,cc,*_r) in cs)} drawn")
