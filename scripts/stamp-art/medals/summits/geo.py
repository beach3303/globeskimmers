"""ISO country code -> continent (the usual seven-continent split; Central America and the Caribbean count as North America)."""
CONT = {
 "Asia": "AF AM AZ BH BD BT BN KH CN CY GE HK IN ID IR IQ IL JP JO KZ KW KG LA LB MO MY MV MN MM NP KP OM PK PS PH QA SA SG KR LK SY TW TJ TH TL TR TM AE UZ VN YE",
 "Europe": "AL AD AT BY BE BA BG HR CZ DK EE FO FI FR DE GI GR GG HU IS IE IM IT JE XK LV LI LT LU MT MD MC ME NL MK NO PL PT RO RU SM RS SK SI ES SJ SE CH UA GB VA AX",
 "Africa": "DZ AO BJ BW BF BI CV CM CF TD KM CG CD CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU YT MA MZ NA NE NG RE RW SH ST SN SC SL SO ZA SS SD TZ TG TN UG EH ZM ZW",
 "North America": "AI AG AW BS BB BZ BM BQ VG CA KY CR CU CW DM DO SV GL GD GP GT HT HN JM MQ MX MS NI PA PR BL KN LC MF PM VC SX TT TC US VI",
 "South America": "AR BO BR CL CO EC FK GF GY PY PE SR UY VE",
 "Oceania": "AS AU CK FJ PF GU KI MH FM NR NC NZ NU NF MP PW PG PN WS SB TK TO TV UM VU WF",
 "Antarctica": "AQ BV GS HM TF",
}
C2C = {}
for k, v in CONT.items():
    for c in v.split():
        C2C[c] = k

def continent(isos, lat=None, lon=None):
    for i in isos:
        if i in C2C:
            # Hawaii and other Pacific islands of the United States are counted with Oceania by position
            if i == "US" and lat is not None and lon is not None and lon < -150 and lat < 30:
                return "Oceania"
            if i == "RU" and lon is not None and lon > 60:
                return "Asia"
            if i == "ID" and lon is not None and lon > 131:
                return "Oceania"
            if i in ("ES", "PT") and lat is not None and lat < 34:
                return "Africa"
            return C2C[i]
    if lat is not None and lat < -60:
        return "Antarctica"
    return "Unknown"
