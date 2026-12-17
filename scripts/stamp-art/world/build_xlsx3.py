#!/usr/bin/env python3
"""The World Stamp Tracker workbook (v3, 2026-11-15): Progress · one sheet per continent · 'To draw by
country' (the flat working list) · Already drawn · Uploaded stamps. Reads world-rows3.json (after
apply_resolution.py; falls back to world-rows2.json). Ticks: 'Done ✓' can be set on a continent sheet OR
on 'To draw by country' — a hidden helper column counts a place as done when either is ticked."""
import json, os, sys, shutil
from collections import defaultdict, Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1
REPO = "/Users/lobster/Developer/globeskimmers"; COUNTRIES = W1.COUNTRIES
SRC = f"{S}/world-rows3.json" if os.path.exists(f"{S}/world-rows3.json") else f"{S}/world-rows2.json"
rows = json.load(open(SRC)); TODAY = "2026-11-15"
keep = [r for r in rows if not r["art"]]; drawn = [r for r in rows if r["art"]]
by_cc = defaultdict(list); drawn_cc = Counter(); src_cc = defaultdict(Counter)
for r in keep: by_cc[r["cc"]].append(r); src_cc[r["cc"]][r["source"]] += 1
for r in drawn: drawn_cc[r["cc"]] += 1
S_TODAY, S_SQL, S_PIN = "In the app today", "In the app once the SQL runs", "Needs a hand pin"
H_FILL = PatternFill("solid", fgColor="0F766E"); H2_FILL = PatternFill("solid", fgColor="9A3412"); H3_FILL = PatternFill("solid", fgColor="1E3A8A"); H_FONT = Font(bold=True, color="FFFFFF")
TITLE = Font(bold=True, size=15); NOTE = Font(italic=True, color="555555", size=9); GREEN = PatternFill("solid", fgColor="DCFCE7"); MONO = Font(name="Menlo", size=9)
WRAP = Alignment(wrap_text=True, vertical="top")
def header(ws, row, col, labels, fill):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=lab); c.font = H_FONT; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical="center")
def widths(ws, spec):
    for col, w in spec.items(): ws.column_dimensions[col].width = w
def where_of(r): return r["where"] + (f"  · listed as: {r['listed_as']}" if r.get("listed_as") else "")
wb = openpyxl.Workbook(); prog = wb.active; prog.title = "Progress"; meta = {}
# The flat working list is built first so the continent sheets can point at its rows.
flat = []   # (continent, rank, country, r) in sheet order
for continent, cs in COUNTRIES.items():
    for rank, (country, cc, *_r) in enumerate(sorted(cs, key=lambda x: -x[3]), 1):
        for r in by_cc.get(cc, []): flat.append((continent, rank, country, r))
flat_row = {id(r): 5 + k for k, (_, _, _, r) in enumerate(flat)}
FLAT = "'To draw by country'"
CCOLS = ["Rank", "Country / territory", "Sub-region", "Visitors (millions)", "Year", "Basis / note", "Places to draw", "…in the app today", "…in the app once the SQL runs", "…need a hand pin", "Already drawn (on the server)", "Places ✓", "Done %", "All stamps done ✓"]
PCOLS = ["Country rank", "Country", "Tier", "Source", "#", "Place", "Where", "Category", "File name for the stamp", "Done ✓", "done (either sheet)"]
P0 = 16   # places block starts at column P; the helper column is Z
cont_row = {}
for continent, cs in COUNTRIES.items():
    ws = wb.create_sheet(continent); ranked = sorted(cs, key=lambda x: -x[3])
    ws.cell(row=1, column=1, value=f"{continent} · countries ranked by international visitors, with every stamp still to draw").font = TITLE
    ws.cell(row=2, column=1, value="Left: the ranking (tick 'All stamps done ✓' when a whole country is finished). Right: every place still to draw, with the exact file name the app looks for; tick 'Done ✓' per place here or on the 'To draw by country' sheet — either counts. Source: 'In the app today' = the stamp works the moment the file is uploaded · 'In the app once the SQL runs' = Claude prepared the database row (scripts/stamp-art/world/d1-world-rows.sql) · 'Needs a hand pin' = no coordinates found yet; Claude pins it by hand when its art arrives. Where a place already lives in the database under another name, that name is used (the file name follows it) and the list name is kept as 'listed as'.").font = NOTE
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=25); ws.cell(row=2, column=1).alignment = WRAP; ws.row_dimensions[2].height = 66
    header(ws, 4, 1, CCOLS, H_FILL); header(ws, 4, P0, PCOLS, H2_FILL); ws.row_dimensions[4].height = 32
    pr = 5
    for rank, (country, cc, *_r) in enumerate(ranked, 1):
        for r in by_cc.get(cc, []):
            fr = flat_row[id(r)]; cont_row[id(r)] = (continent, pr)
            vals = [rank, country, r["tier"], r["source"], r["n"], r["name"], where_of(r), r["category"], r["file"], None,
                    f'=IF(OR($Y{pr}="✓",$Y{pr}="x",{FLAT}!$J{fr}="✓",{FLAT}!$J{fr}="x"),1,0)']
            for i, v in enumerate(vals):
                c = ws.cell(row=pr, column=P0 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i in (5, 6)))
                if i == 8: c.font = MONO
            pr += 1
    pend = max(pr - 1, 5); cr = 5; crow = {}
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(ranked, 1):
        sc = src_cc[cc]
        vals = [rank, country, sub, arr, year, ("approx. · " if approx else "") + basis, len(by_cc.get(cc, [])), sc.get(S_TODAY, 0), sc.get(S_SQL, 0), sc.get(S_PIN, 0), drawn_cc.get(cc, 0),
                f'=SUMIFS($Z$5:$Z${pend},$Q$5:$Q${pend},$B{cr})', f'=IF(G{cr}=0,"",L{cr}/G{cr})', None]
        for i, v in enumerate(vals):
            c = ws.cell(row=cr, column=1 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i == 5))
            if i == 3: c.number_format = "0.0#"
            if i == 12: c.number_format = "0%"
        crow[country] = cr; cr += 1
    cend = cr - 1
    dv = DataValidation(type="list", formula1='"✓,x"', allow_blank=True); dv.errorStyle = "information"; ws.add_data_validation(dv); dv.add(f"N5:N{cend}"); dv.add(f"Y5:Y{pend}")
    ws.conditional_formatting.add(f"A5:N{cend}", FormulaRule(formula=['OR($N5="✓",$N5="x")'], fill=GREEN))
    ws.conditional_formatting.add(f"P5:Y{pend}", FormulaRule(formula=['$Z5=1'], fill=GREEN))
    ws.freeze_panes = "A5"; ws.auto_filter.ref = f"P4:Y{pend}"; ws.column_dimensions["Z"].hidden = True
    widths(ws, {"A": 6, "B": 22, "C": 16, "D": 11, "E": 7, "F": 44, "G": 9, "H": 10, "I": 11, "J": 10, "K": 11, "L": 9, "M": 8, "N": 11, "O": 3,
                "P": 8, "Q": 20, "R": 16, "S": 24, "T": 6, "U": 36, "V": 26, "W": 14, "X": 40, "Y": 9})
    meta[continent] = dict(cend=cend, pend=pend, crow=crow)
# ---- To draw by country (flat) ----
fl = wb.create_sheet("To draw by country", 1)
fl.cell(row=1, column=1, value=f"To draw by country · {len(flat)} stamps still to draw, every country in one list").font = TITLE
fl.cell(row=2, column=1, value="Filter the Country column (the ▼ on the header) to work one country at a time; countries appear in visitor order inside each continent, World-famous places first. Tick 'Done ✓' here or on the continent sheet — either counts everywhere. The file name is the only thing that has to be exact.").font = NOTE
fl.merge_cells(start_row=2, start_column=1, end_row=2, end_column=11); fl.cell(row=2, column=1).alignment = WRAP; fl.row_dimensions[2].height = 30
header(fl, 4, 1, ["Continent", "Country", "Country rank", "Tier", "#", "Place", "Where", "Source", "File name for the stamp", "Done ✓", "done (either sheet)"], H3_FILL); fl.row_dimensions[4].height = 30
for k, (continent, rank, country, r) in enumerate(flat):
    fr = 5 + k; cont, prow = cont_row[id(r)]
    vals = [continent, country, rank, r["tier"], r["n"], r["name"], where_of(r), r["source"], r["file"], None, f"=IF(OR($J{fr}=\"✓\",$J{fr}=\"x\",'{cont}'!$Y{prow}=\"✓\",'{cont}'!$Y{prow}=\"x\"),1,0)"]
    for i, v in enumerate(vals):
        c = fl.cell(row=fr, column=1 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i in (5, 6)))
        if i == 8: c.font = MONO
fend = 4 + len(flat)
dvf = DataValidation(type="list", formula1='"✓,x"', allow_blank=True); dvf.errorStyle = "information"; fl.add_data_validation(dvf); dvf.add(f"J5:J{fend}")
fl.conditional_formatting.add(f"A5:J{fend}", FormulaRule(formula=['$K5=1'], fill=GREEN))
fl.freeze_panes = "A5"; fl.auto_filter.ref = f"A4:J{fend}"; fl.column_dimensions["K"].hidden = True
widths(fl, {"A": 14, "B": 20, "C": 8, "D": 16, "E": 6, "F": 36, "G": 28, "H": 26, "I": 40, "J": 9})
# ---- Already drawn ----
ad = wb.create_sheet("Already drawn")
ad.cell(row=1, column=1, value=f"Already drawn · {len(drawn)} places in the lists that already have a stamp on the server (left out of the lists to draw)").font = TITLE
ad.cell(row=2, column=1, value=f"Checked against the app's stamp-art store on {TODAY} (every file-name variant). 'Database row' says whether the app can award the stamp: in the app today, once the SQL runs, or still needing a hand pin. The full inventory of uploaded files is on the 'Uploaded stamps' sheet.").font = NOTE
ad.merge_cells(start_row=2, start_column=1, end_row=2, end_column=7); ad.cell(row=2, column=1).alignment = WRAP; ad.row_dimensions[2].height = 30
header(ad, 4, 1, ["Continent", "Country", "Tier", "Place", "Where", "File on the server", "Database row"], H_FILL)
for i, r in enumerate(sorted(drawn, key=lambda r: (list(COUNTRIES).index(r["continent"]), r["rank"], r["n"])), 5):
    for j, v in enumerate([r["continent"], r["country"], r["tier"], r["name"], where_of(r), r["art"], r["source"].replace("Needs a database row", S_PIN)]):
        c = ad.cell(row=i, column=1 + j, value=v)
        if j == 5: c.font = MONO
ad.freeze_panes = "A5"; ad.auto_filter.ref = f"A4:G{4 + len(drawn)}"; widths(ad, {"A": 14, "B": 20, "C": 16, "D": 34, "E": 22, "F": 40, "G": 26})
# ---- Uploaded stamps ----
inv = json.load(open(f"{S}/uploaded-inventory.json")); up = wb.create_sheet("Uploaded stamps")
live = [i for i in inv if i["file"]]; missing = [i for i in inv if not i["file"]]
up.cell(row=1, column=1, value=f"Uploaded stamps · {len(live)} stamp files on the server (the 1,000 icon set, the 63 US national parks, other uploads)").font = TITLE
up.cell(row=2, column=1, value=f"Every file name was checked live on the app's stamp-art store on {TODAY}. 'Live check' says yes when the file exists; the {len(missing)} rows marked missing are in the 1,000 list but have no file (held back, e.g. trademarked names) and still need a stamp.").font = NOTE
up.merge_cells(start_row=2, start_column=1, end_row=2, end_column=8); up.cell(row=2, column=1).alignment = WRAP; up.row_dimensions[2].height = 30
header(up, 4, 1, ["#", "Place", "City / where", "Country", "Set", "List no.", "File on the server", f"Live check {TODAY}"], H_FILL)
order = {"1,000 icon set": 0, "US national parks": 1, "other upload": 2}
for k, i in enumerate(sorted(inv, key=lambda i: (order[i["set"]], i["n"] or 0, i["country"], i["name"])), 1):
    for j, v in enumerate([k, i["name"], i["where"], i["country"], i["set"], i["n"], i["file"] or "", "yes" if i["file"] else "missing"]):
        c = up.cell(row=4 + k, column=1 + j, value=v)
        if j == 6: c.font = MONO
        if j == 7 and not i["file"]: c.font = Font(color="9F1239", bold=True)
up.freeze_panes = "A5"; up.auto_filter.ref = f"A4:H{4 + len(inv)}"; widths(up, {"A": 6, "B": 36, "C": 24, "D": 20, "E": 16, "F": 8, "G": 40, "H": 12})
# ---- Progress ----
tot_src = Counter(r["source"] for r in keep)
prog.cell(row=1, column=1, value="GlobeSkimmers · World stamp tracker").font = TITLE
tips = ["One sheet per continent, plus 'To draw by country': the same places as one flat list you can filter by country. Countries are ranked by international visitors (latest full year published); inside a country the places run World-famous → National → Regional.",
        "To tick a place: click its 'Done ✓' cell and pick ✓ from the dropdown (typing ✓ or x works too) — on either sheet, both count. Tick 'All stamps done ✓' on the ranking when a whole country is finished. Rows turn green and the counts here follow.",
        f"Source: 'In the app today' ({tot_src.get(S_TODAY, 0)}) = the stamp exists in the app and only lacks art — upload the file and it shows. 'In the app once the SQL runs' ({tot_src.get(S_SQL, 0)}) = Claude prepared the database row in scripts/stamp-art/world/d1-world-rows.sql. 'Needs a hand pin' ({tot_src.get(S_PIN, 0)}) = no coordinates found yet; Claude pins it when its art arrives.",
        "Places that already have a stamp on the server were removed from the lists and sit on 'Already drawn'; the full inventory of uploaded files is on 'Uploaded stamps'.",
        "Finished art goes into ~/Desktop/Stamp inbox named after the place; `python3 scripts/stamp-art/intake.py` squares it, matches the name and writes the upload command. The file name column is the only thing that has to be exact.",
        f"Built {TODAY} · {len(keep)} places to draw across {sum(len(v) for v in COUNTRIES.values())} countries and territories · {len(drawn)} already drawn · database export of 2026-09-28."]
for i, t in enumerate(tips, 2):
    c = prog.cell(row=i, column=1, value=t); c.font = NOTE; prog.merge_cells(start_row=i, start_column=1, end_row=i, end_column=10)
r0 = 9; header(prog, r0, 1, ["Continent", "Countries", "Countries ✓", "Places to draw", "Places ✓", "Done %", "Already drawn"], H_FILL); r = r0 + 1
for continent in COUNTRIES:
    m = meta[continent]; q = f"'{continent}'"
    vals = [continent, f"=COUNTA({q}!$B$5:$B${m['cend']})", f'=COUNTIF({q}!$N$5:$N${m["cend"]},"✓")+COUNTIF({q}!$N$5:$N${m["cend"]},"x")', f"=COUNTA({q}!$U$5:$U${m['pend']})",
            f"=SUM({q}!$Z$5:$Z${m['pend']})", f'=IF(D{r}=0,"",E{r}/D{r})', sum(drawn_cc.get(cc, 0) for (_, cc, *_r) in COUNTRIES[continent])]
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
        vals = [continent, rank, country, arr, year, f"={q}!G{cr}", f"={q}!L{cr}", f'=IF(F{r}=0,"",G{r}/F{r})', f"={q}!K{cr}", f'=IF({q}!N{cr}="","",{q}!N{cr})']
        for i, v in enumerate(vals):
            c = prog.cell(row=r, column=1 + i, value=v)
            if i == 3: c.number_format = "0.0#"
            if i == 7: c.number_format = "0%"
        r += 1
prog.conditional_formatting.add(f"A{first}:J{r-1}", FormulaRule(formula=[f'OR($J{first}="✓",$J{first}="x")'], fill=GREEN))
prog.freeze_panes = f"A{r0+1}"; widths(prog, {"A": 16, "B": 10, "C": 24, "D": 14, "E": 9, "F": 14, "G": 10, "H": 9, "I": 13, "J": 20})
out = os.path.expanduser("~/Desktop/Globeskimmers-World-Stamp-Tracker.xlsx"); wb.save(out); shutil.copy(out, f"{REPO}/Claude outputs/Globeskimmers-World-Stamp-Tracker.xlsx")
print("saved", out, os.path.getsize(out), "bytes | to draw:", len(keep), "| already drawn:", len(drawn), "| sources:", dict(tot_src))
for continent in COUNTRIES:
    cs = COUNTRIES[continent]; print(f"  {continent}: {sum(len(by_cc.get(cc,[])) for (_,cc,*_r) in cs)} to draw, {sum(drawn_cc.get(cc,0) for (_,cc,*_r) in cs)} drawn")
