"""Check that the CSV files reproduce the figures verified for the study (Dec 2026). Exit code 1 on mismatch."""
import csv, pathlib, sys
D = pathlib.Path(__file__).resolve().parent.parent / "data"
def rd(n): return list(csv.DictReader(open(D / n, encoding="utf-8")))
dev = {(r["country_code"], r["device_type"]): int(r["monthly_search_volume"]) for r in rd("volumes_country_device.csv")}
br = {(r["country_code"], r["brand"]): int(r["monthly_search_volume"]) for r in rd("volumes_country_brand.csv")}
tot = {r["country_code"]: r for r in rd("country_totals.csv")}
ml = {r["metric"]: float(r["value"]) for r in rd("multilingual_global.csv")}
cat = {r["product_category_fr"]: r for r in rd("multilingual_by_category.csv")}
EXPECT_DEV = {("FR","dishwasher"):61310,("FR","oven"):59610,("FR","heating_thermostat"):57350,("FR","coffee_machine"):44810,("FR","air_conditioner"):34650,("FR","washing_machine"):30650,("FR","tv"):10570,
 ("DE","coffee_machine"):64300,("DE","tv"):35460,("DE","phone"):33210,("DE","toys_consoles"):29460,("DE","oven"):23090,("DE","washing_machine"):22520,
 ("IT","heating_thermostat"):64670,("IT","washing_machine"):42950,("IT","dishwasher"):28610,("IT","oven"):24900,("IT","air_conditioner"):16290,
 ("ES","washing_machine"):22030,("ES","air_conditioner"):18070,("ES","coffee_machine"):12200,("ES","heating_thermostat"):12030,("ES","car"):11910,
 ("GB","heating_thermostat"):53820,("GB","washing_machine"):38680,("GB","oven"):36850,("GB","dishwasher"):32410,("GB","coffee_machine"):26040,
 ("NL","coffee_machine"):13280,("NL","air_conditioner"):9480,("NL","air_fryer"):9280,("NL","oven"):9060,
 ("PL","washing_machine"):13390,("PL","coffee_machine"):11760,("PL","dishwasher"):9470,("PL","car"):9340}
EXPECT_BR = {("FR","De'Longhi"):34030,("FR","Whirlpool"):30440,("FR","Bosch"):23280,("FR","Valberg"):18620,("FR","LEGO"):17040,("FR","Candy"):15750,("FR","Philips"):14930,("FR","Electrolux"):14790,("FR","Beko"):13580,("FR","Samsung"):12490,("FR","LG"):3910,("FR","IKEA"):11070,
 ("DE","Bosch"):40890,("DE","Siemens"):35050,("DE","De'Longhi"):35880,("DE","Playmobil"):26800,("DE","Samsung"):12710,("DE","IKEA"):15680,
 ("GB","LEGO"):13090,("GB","Samsung"):7340,("GB","IKEA"):16960,("GB","Bosch"):27020,("GB","Hotpoint"):25550,("GB","Indesit"):21730,("GB","Honeywell"):14930,
 ("IT","LEGO"):9380,("IT","Samsung"):9840,("IT","Candy"):30930,("IT","Whirlpool"):16180,("IT","Perry"):15360,
 ("PL","LEGO"):4610,("PL","Samsung"):4090,("PL","Bosch"):8620,("PL","Electrolux"):7590,("PL","Whirlpool"):7270,("PL","De'Longhi"):6930,
 ("ES","LEGO"):1250,("ES","Samsung"):1910,("ES","De'Longhi"):8650,("ES","Bosch"):8460,("ES","Balay"):8350}
EXPECT_TOT = {"FR":(4941,837340,55),"DE":(4975,965100,34),"IT":(2717,495350,53),"ES":(2865,264110,46),"GB":(2829,613700,47),"NL":(2439,282470,31),"PL":(2536,219490,34)}
bad = []
mg = {r["country_code"]: int(r["monthly_search_volume"]) for r in rd("product_line_magnifica.csv")}
for c, v in {"FR":27000,"DE":25010,"GB":6170,"ES":6020,"NL":4940,"IT":4180,"PL":2760}.items():
    if mg.get(c) != v: bad.append(("magnifica", c, mg.get(c), v))
for k, v in EXPECT_DEV.items():
    if dev.get(k) != v: bad.append(("device", k, dev.get(k), v))
for k, v in EXPECT_BR.items():
    if br.get(k) != v: bad.append(("brand", k, br.get(k), v))
for c, (q, vol, sh) in EXPECT_TOT.items():
    t = tot[c]
    if (int(t["manual_queries"]), int(t["monthly_search_volume"]), int(t["share_of_volume_naming_a_device_pct"])) != (q, vol, sh): bad.append(("total", c, t, (q, vol, sh)))
for k, v in {"notices_with_5plus_languages_including_french":162090,"median_french_page_share_pct":13.2,"mean_french_page_share_pct":14.1,
             "share_of_notices_with_french_below_10pct_pct":33.2,"notices_with_20plus_languages_in_same_pdf":17344}.items():
    if ml.get(k) != v: bad.append(("multilingual", k, ml.get(k), v))
for name, (share, n, pages, langs) in {"Nettoyeur haute pression":(6.2,842,157,25),"Tondeuse à gazon":(7.6,2196,168,14),"Aspirateur":(10.0,5740,84,12)}.items():
    r = cat[name]
    if (float(r["median_french_page_share_pct"]), int(r["n_notices"]), float(r["median_total_pages"]), float(r["median_n_languages"])) != (share, n, pages, langs): bad.append(("category", name, r, (share, n, pages, langs)))
print(f"checked {len(EXPECT_DEV)+len(EXPECT_BR)+len(EXPECT_TOT)+5+3+7} figures, {len(bad)} mismatches")
for b in bad: print("MISMATCH", b)
sys.exit(1 if bad else 0)
