import json, os, sys, shutil
from collections import defaultdict, Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1
REPO = "/Users/lobster/Developer/globeskimmers"
rows = json.load(open(f"{S}/world-rows.json"))
COUNTRIES = W1.COUNTRIES

# ---- GlobeSkimmers DB: stampable rows per country ----
NAMES = {"united states":"US","canada":"CA","japan":"JP","italy":"IT","philippines":"PH","france":"FR","united kingdom":"GB","mexico":"MX","switzerland":"CH","thailand":"TH","turkey":"TR","china":"CN","australia":"AU","spain":"ES","vietnam":"VN","united arab emirates":"AE","south korea":"KR","austria":"AT","malaysia":"MY","germany":"DE","india":"IN","saudi arabia":"SA","netherlands":"NL","singapore":"SG","egypt":"EG","czech republic":"CZ","south africa":"ZA","morocco":"MA","brazil":"BR","taiwan":"TW","new zealand":"NZ","greece":"GR","portugal":"PT","argentina":"AR","poland":"PL","peru":"PE","hong kong":"HK","hong kong (territory)":"HK","indonesia":"ID","croatia":"HR","colombia":"CO","kenya":"KE","tunisia":"TN","ireland":"IE","norway":"NO","ethiopia":"ET","iceland":"IS","algeria":"DZ","namibia":"NA","tanzania":"TZ","chile":"CL","hungary":"HU","belgium":"BE","nepal":"NP","israel":"IL","ghana":"GH","mauritius":"MU","costa rica":"CR","cambodia":"KH","sri lanka":"LK","jordan":"JO","uganda":"UG","ecuador":"EC","qatar":"QA","rwanda":"RW","macau":"MO","macao":"MO","maldives":"MV","uzbekistan":"UZ","dominican republic":"DO","puerto rico":"PR","guatemala":"GT","jamaica":"JM","cuba":"CU","panama":"PA","bahamas":"BS","uruguay":"UY","bolivia":"BO","zimbabwe":"ZW","fiji":"FJ","french polynesia":"PF","samoa":"WS","cook islands":"CK","vanuatu":"VU","palau":"PW"}
db = json.load(open(f"{REPO}/scripts/film-spots/.cache/attractions_export.json"))["rows"]
stampable = Counter()
for r in db:
    c = str(r.get("country", "")).strip(); cc = c.upper() if len(c) == 2 else NAMES.get(c.lower())
    if cc and r.get("scope") in ("world", "national", "regional"): stampable[cc] += 1

keep = [r for r in rows if not r["art"]]; drawn = [r for r in rows if r["art"]]
by_cc = defaultdict(list); drawn_cc = Counter()
for r in keep: by_cc[r["cc"]].append(r)
for r in drawn: drawn_cc[r["cc"]] += 1

# ---- styles ----
H_FILL = PatternFill("solid", fgColor="0F766E"); H2_FILL = PatternFill("solid", fgColor="9A3412")
H_FONT = Font(bold=True, color="FFFFFF"); TITLE = Font(bold=True, size=15); NOTE = Font(italic=True, color="555555", size=9)
GREEN = PatternFill("solid", fgColor="DCFCE7"); THIN = Side(style="thin", color="E5E7EB")
WRAP = Alignment(wrap_text=True, vertical="top"); CENTER = Alignment(horizontal="center", vertical="top")
def header(ws, row, col, labels, fill):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=lab); c.font = H_FONT; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical="center")
def widths(ws, spec):
    for col, w in spec.items(): ws.column_dimensions[col].width = w

wb = openpyxl.Workbook()
prog = wb.active; prog.title = "Progress"
sheet_meta = {}   # continent -> dict(cend, pend, country_rows{country: row})
CCOLS = ["Rank", "Country / territory", "Sub-region", "Visitors (millions)", "Year", "Basis / note", "Places to draw", "Already drawn (on the server)", "In the GlobeSkimmers DB (stampable)", "Places ✓", "Done %", "All stamps done ✓"]
PCOLS = ["Country rank", "Country", "Type", "#", "Place", "Where", "Category", "File name for the stamp", "Done ✓"]
P0 = 14   # places block starts at column N

for continent, cs in COUNTRIES.items():
    ws = wb.create_sheet(continent)
    ranked = sorted(cs, key=lambda x: -x[3])
    ws.cell(row=1, column=1, value=f"{continent} · countries ranked by international visitors, with the stamps still to draw").font = TITLE
    ws.cell(row=2, column=1, value="Left: the ranking (tick 'All stamps done ✓' when a whole country is finished). Right: the places to draw, tourist favorites then local favorites, with the exact file name the app looks for; tick 'Done ✓' per place. Places that already have a stamp on the server were removed (count shown per country, names on the 'Already drawn' sheet). Visitor figures are the latest full year each country has published; 'approx.' marks figures that sources disagree on.").font = NOTE
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=22); ws.cell(row=2, column=1).alignment = WRAP; ws.row_dimensions[2].height = 42
    header(ws, 4, 1, CCOLS, H_FILL); header(ws, 4, P0, PCOLS, H2_FILL); ws.row_dimensions[4].height = 32
    # places block first (to know the range)
    pr = 5; crow = {}
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(ranked, 1):
        for r in by_cc.get(cc, []):
            vals = [rank, country, r["type"], r["n"], r["name"], r["where"], r["category"], r["file"], None]
            for i, v in enumerate(vals):
                c = ws.cell(row=pr, column=P0 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i in (4, 5)))
                if i == 7: c.font = Font(name="Menlo", size=9)
            pr += 1
    pend = max(pr - 1, 5)
    # country block
    cr = 5
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(ranked, 1):
        n_draw = len(by_cc.get(cc, [])); n_done = drawn_cc.get(cc, 0)
        vals = [rank, country, sub, arr, year, ("approx. · " if approx else "") + basis, n_draw, n_done, stampable.get(cc, 0),
                f'=COUNTIFS($O$5:$O${pend},$B{cr},$V$5:$V${pend},"✓")+COUNTIFS($O$5:$O${pend},$B{cr},$V$5:$V${pend},"x")', f'=IF(G{cr}=0,"",J{cr}/G{cr})', None]
        for i, v in enumerate(vals):
            c = ws.cell(row=cr, column=1 + i, value=v); c.alignment = Alignment(vertical="top", wrap_text=(i == 5))
            if i == 3: c.number_format = "0.0#"
            if i == 10: c.number_format = "0%"
        crow[country] = cr; cr += 1
    cend = cr - 1
    # ticks: dropdown with ✓ (typing ✓ or x by hand also works)
    dv = DataValidation(type="list", formula1='"✓,x"', allow_blank=True); dv.error = "Pick ✓ (or x) from the list, or leave blank"; dv.errorStyle = "information"
    ws.add_data_validation(dv); dv.add(f"L5:L{cend}"); dv.add(f"V5:V{pend}")
    ws.conditional_formatting.add(f"A5:L{cend}", FormulaRule(formula=[f'OR($L5="✓",$L5="x")'], fill=GREEN))
    ws.conditional_formatting.add(f"N5:V{pend}", FormulaRule(formula=[f'OR($V5="✓",$V5="x")'], fill=GREEN))
    ws.freeze_panes = "A5"; ws.auto_filter.ref = f"N4:V{pend}"
    widths(ws, {"A": 6, "B": 22, "C": 16, "D": 11, "E": 7, "F": 44, "G": 9, "H": 11, "I": 12, "J": 9, "K": 8, "L": 11, "M": 3,
                "N": 8, "O": 20, "P": 15, "Q": 5, "R": 34, "S": 22, "T": 14, "U": 40, "V": 9})
    sheet_meta[continent] = dict(cend=cend, pend=pend, crow=crow)

# ---- Already drawn sheet ----
ad = wb.create_sheet("Already drawn")
ad.cell(row=1, column=1, value=f"Already drawn · {len(drawn)} places with a stamp on the server (left out of the continent sheets)").font = TITLE
ad.cell(row=2, column=1, value="Checked live on 2026-11-15 against the app's stamp-art store (the 1,000 icon set, the US national parks, and any later uploads). A place is listed here when any of its file-name variants exists on the server.").font = NOTE
header(ad, 4, 1, ["Continent", "Country", "Type", "Place", "Where", "File on the server"], H_FILL)
for i, r in enumerate(sorted(drawn, key=lambda r: (list(COUNTRIES).index(r["continent"]), r["rank"], r["type"], r["n"])), 5):
    for j, v in enumerate([r["continent"], r["country"], r["type"], r["name"], r["where"], r["art"]]):
        c = ad.cell(row=i, column=1 + j, value=v)
        if j == 5: c.font = Font(name="Menlo", size=9)
ad.freeze_panes = "A5"; widths(ad, {"A": 14, "B": 20, "C": 15, "D": 34, "E": 22, "F": 40})

# ---- Uploaded stamps sheet: the full inventory on the server ----
inv = json.load(open(f"{S}/uploaded-inventory.json"))
up = wb.create_sheet("Uploaded stamps")
live = [i for i in inv if i["file"]]; missing = [i for i in inv if not i["file"]]
up.cell(row=1, column=1, value=f"Uploaded stamps · {len(live)} stamp files on the server (the 1,000 icon set, the 63 US national parks, other uploads)").font = TITLE
up.cell(row=2, column=1, value=f"Every file name was checked live on the app's stamp-art store on 2026-11-15. 'Live check' says yes when the file exists; the {len(missing)} rows marked missing are in the 1,000 list but have no file (held back, e.g. trademarked names) and still need a stamp. These places are left out of the continent sheets.").font = NOTE
up.merge_cells(start_row=2, start_column=1, end_row=2, end_column=8); up.cell(row=2, column=1).alignment = WRAP; up.row_dimensions[2].height = 30
header(up, 4, 1, ["#", "Place", "City / where", "Country", "Set", "List no.", "File on the server", "Live check 2026-11-15"], H_FILL)
order = {"1,000 icon set": 0, "US national parks": 1, "other upload": 2}
inv_sorted = sorted(inv, key=lambda i: (order[i["set"]], i["n"] or 0, i["country"], i["name"]))
for k, i in enumerate(inv_sorted, 1):
    vals = [k, i["name"], i["where"], i["country"], i["set"], i["n"], i["file"] or "", "yes" if i["file"] else "missing"]
    for j, v in enumerate(vals):
        c = up.cell(row=4 + k, column=1 + j, value=v)
        if j == 6: c.font = Font(name="Menlo", size=9)
        if j == 7 and not i["file"]: c.font = Font(color="9F1239", bold=True)
up.freeze_panes = "A5"; up.auto_filter.ref = f"A4:H{4 + len(inv_sorted)}"
widths(up, {"A": 6, "B": 36, "C": 24, "D": 20, "E": 16, "F": 8, "G": 40, "H": 12})

# ---- Progress sheet ----
prog.cell(row=1, column=1, value="GlobeSkimmers · World stamp tracker").font = TITLE
tips = ["One sheet per continent. Countries are ranked by international visitors (latest full year published). Under each ranking, the places to draw: tourist favorites first, then local favorites.",
        "To tick a place: click its 'Done ✓' cell and pick ✓ from the dropdown (typing ✓ or x works too). Tick 'All stamps done ✓' on the ranking when a whole country is finished. Rows turn green.",
        "Places that already have a stamp on the server were removed from the lists (the 1,000 icon set, the US national parks and later uploads); they are counted per country and listed on the 'Already drawn' sheet.",
        "File names are exactly what the app looks for: upload <file name> to stamp-art/ and the stamp appears, no release needed. The Philippines (439) and China (611) have their own full lists; the rows here are their first stamps.",
        "'Uploaded stamps' lists every stamp file already on the server (the 1,000 icon set, the 63 US national parks and other uploads), verified live; 'Already drawn' is the subset of the continent lists that was removed because of it.",
        f"Built 2026-11-15 · {len(keep)} places to draw across {sum(len(v) for v in COUNTRIES.values())} countries and territories · {len(drawn)} already drawn."]
for i, t in enumerate(tips, 2):
    c = prog.cell(row=i, column=1, value=t); c.font = NOTE; prog.merge_cells(start_row=i, start_column=1, end_row=i, end_column=10)
r0 = 9
header(prog, r0, 1, ["Continent", "Countries", "Countries ✓", "Places to draw", "Places ✓", "Done %", "Already drawn"], H_FILL)
r = r0 + 1
for continent in COUNTRIES:
    m = sheet_meta[continent]; q = f"'{continent}'"
    vals = [continent, f"=COUNTA({q}!$B$5:$B${m['cend']})", f'=COUNTIF({q}!$L$5:$L${m["cend"]},"✓")+COUNTIF({q}!$L$5:$L${m["cend"]},"x")',
            f"=COUNTA({q}!$R$5:$R${m['pend']})", f'=COUNTIF({q}!$V$5:$V${m["pend"]},"✓")+COUNTIF({q}!$V$5:$V${m["pend"]},"x")', f'=IF(D{r}=0,"",E{r}/D{r})',
            sum(drawn_cc.get(cc, 0) for (_, cc, *_r) in COUNTRIES[continent])]
    for i, v in enumerate(vals):
        c = prog.cell(row=r, column=1 + i, value=v)
        if i == 5: c.number_format = "0%"
    r += 1
tot = r
prog.cell(row=tot, column=1, value="World").font = Font(bold=True)
for col in "BCDEG":
    prog[f"{col}{tot}"] = f"=SUM({col}{r0+1}:{col}{tot-1})"; prog[f"{col}{tot}"].font = Font(bold=True)
prog[f"F{tot}"] = f'=IF(D{tot}=0,"",E{tot}/D{tot})'; prog[f"F{tot}"].number_format = "0%"; prog[f"F{tot}"].font = Font(bold=True)
r = tot + 3
header(prog, r, 1, ["Continent", "Rank", "Country / territory", "Visitors (millions)", "Year", "Places to draw", "Places ✓", "Done %", "Already drawn", "All stamps done ✓ (tick on the continent sheet)"], H2_FILL)
r += 1; first = r
for continent, cs in COUNTRIES.items():
    m = sheet_meta[continent]; q = f"'{continent}'"
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(sorted(cs, key=lambda x: -x[3]), 1):
        cr = m["crow"][country]
        vals = [continent, rank, country, arr, year, f"={q}!G{cr}", f"={q}!J{cr}", f'=IF(F{r}=0,"",G{r}/F{r})', f"={q}!H{cr}", f'=IF({q}!L{cr}="","",{q}!L{cr})']
        for i, v in enumerate(vals):
            c = prog.cell(row=r, column=1 + i, value=v)
            if i == 3: c.number_format = "0.0#"
            if i == 7: c.number_format = "0%"
        r += 1
prog.conditional_formatting.add(f"A{first}:J{r-1}", FormulaRule(formula=[f'OR($J{first}="✓",$J{first}="x")'], fill=GREEN))
prog.freeze_panes = f"A{r0+1}"
widths(prog, {"A": 16, "B": 10, "C": 24, "D": 14, "E": 9, "F": 14, "G": 10, "H": 9, "I": 13, "J": 20})

out = os.path.expanduser("~/Desktop/Globeskimmers-World-Stamp-Tracker.xlsx")
wb.save(out); shutil.copy(out, f"{REPO}/Claude outputs/Globeskimmers-World-Stamp-Tracker.xlsx")
print("saved", out, os.path.getsize(out), "bytes")
print("to draw:", len(keep), "| already drawn:", len(drawn))
for continent in COUNTRIES:
    cs = COUNTRIES[continent]; print(f"  {continent}: {len(cs)} countries, {sum(len(by_cc.get(cc,[])) for (_,cc,*_r) in cs)} to draw, {sum(drawn_cc.get(cc,0) for (_,cc,*_r) in cs)} drawn")
