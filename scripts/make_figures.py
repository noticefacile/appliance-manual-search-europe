"""Reproduce the study charts from the CSV files in ../data. Usage: python scripts/make_figures.py"""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, FIG = ROOT / "data", ROOT / "figures"
FIG.mkdir(exist_ok=True)
BLUE, INK, INK2 = "#2a78d6", "#0b0b0b", "#52514e"
LABEL = {"dishwasher": "Dishwasher", "oven": "Oven", "heating_thermostat": "Heating, thermostat",
         "coffee_machine": "Coffee machine", "tv": "TV", "phone": "Phone", "washing_machine": "Washing machine",
         "air_conditioner": "Air conditioner", "air_fryer": "Air fryer", "car": "Car", "toys_consoles": "Toys, consoles"}

def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def fig_devices():
    """Top 3 appliance types per country (monthly Google searches for manuals naming the appliance)."""
    dev, tot = rows("volumes_country_device.csv"), {r["country_code"]: r for r in rows("country_totals.csv")}
    order = ["GB", "FR", "DE", "IT", "ES", "PL", "NL"]
    fig, axes = plt.subplots(4, 2, figsize=(12, 13.2), dpi=110)
    for ax, cc in zip(axes.flat, order):
        top = [r for r in dev if r["country_code"] == cc and int(r["rank_in_country"]) <= 3][::-1]
        vals = [int(r["monthly_search_volume"]) for r in top]
        ax.barh(range(3), vals, color=BLUE, height=0.56)
        for i, v in enumerate(vals):
            ax.text(v + max(vals) * 0.02, i, f"{v:,}", va="center", fontsize=12, color=INK)
        ax.set_yticks(range(3)); ax.set_yticklabels([LABEL.get(r["device_type"], r["device_type"]) for r in top], fontsize=12)
        ax.set_xlim(0, max(vals) * 1.32); ax.set_xticks([])
        for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.set_title(top[0]["country"], loc="left", fontsize=15, fontweight="bold", pad=22)
        ax.text(0, 1.04, f"Share of volume naming an appliance: {tot[cc]['share_of_volume_naming_a_device_pct']}%",
                transform=ax.transAxes, fontsize=10.5, color=INK2)
    axes.flat[-1].axis("off")
    axes.flat[-1].text(0, 0.5, "Each country has its own scale:\ndo not compare bars across countries.\n"
                       "Gaps under 20% between two bars\nare not significant.", fontsize=12.5, color=INK2, va="center")
    fig.suptitle("The appliances most named in manual searches", x=0.04, y=0.985, ha="left", fontsize=20, fontweight="bold")
    fig.text(0.04, 0.012, "Source: Notice Facile, notice-facile.com, Semrush volumes (extracted 18-22 Nov 2026). CC BY 4.0.", fontsize=10, color=INK2)
    fig.tight_layout(rect=(0.02, 0.03, 0.98, 0.96), h_pad=2.2, w_pad=3)
    fig.savefig(FIG / "top_devices_by_country.png"); plt.close(fig)

def fig_brands():
    """Top 10 brands per country by monthly manual-search volume."""
    br = rows("volumes_country_brand.csv")
    order = ["FR", "DE", "GB", "IT", "ES", "PL"]
    fig, axes = plt.subplots(3, 2, figsize=(12, 11), dpi=110)
    for ax, cc in zip(axes.flat, order):
        top = [r for r in br if r["country_code"] == cc][:10][::-1]
        vals = [int(r["monthly_search_volume"]) for r in top]
        ax.barh(range(len(top)), vals, color=BLUE, height=0.6)
        for i, v in enumerate(vals): ax.text(v + max(vals) * 0.02, i, f"{v:,}", va="center", fontsize=9)
        ax.set_yticks(range(len(top))); ax.set_yticklabels([r["brand"] for r in top], fontsize=10)
        ax.set_xlim(0, max(vals) * 1.25); ax.set_xticks([])
        for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
        ax.set_title(top[0]["country"], loc="left", fontweight="bold")
    fig.suptitle("Brands with the most manual searches per month (of the 42 brands tracked)", x=0.04, ha="left", fontsize=16, fontweight="bold")
    fig.text(0.04, 0.01, "Source: Notice Facile, notice-facile.com, Semrush volumes. Brand lists are not exhaustive. CC BY 4.0.", fontsize=9, color=INK2)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95)); fig.savefig(FIG / "top_brands_by_country.png"); plt.close(fig)

def fig_french_share():
    """Median share of pages in French, by category, for multilingual PDFs."""
    rs = sorted(rows("multilingual_by_category.csv"), key=lambda r: float(r["median_french_page_share_pct"]))[:15][::-1]
    fig, ax = plt.subplots(figsize=(9, 6), dpi=110)
    v = [float(r["median_french_page_share_pct"]) for r in rs]
    ax.barh(range(len(rs)), v, color=BLUE, height=0.6)
    for i, x in enumerate(v): ax.text(x + 0.2, i, f"{x} %", va="center", fontsize=9)
    ax.set_yticks(range(len(rs))); ax.set_yticklabels([r["product_category_fr"] for r in rs], fontsize=9)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlabel("Median share of pages in French (%)")
    ax.set_title("French share of pages in multilingual manuals (15 lowest categories, n >= 300)", loc="left", fontsize=12, fontweight="bold")
    fig.text(0.01, 0.01, "Source: Notice Facile, notice-facile.com. CC BY 4.0.", fontsize=8, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(FIG / "french_share_by_category.png"); plt.close(fig)

if __name__ == "__main__":
    fig_devices(); fig_brands(); fig_french_share(); print("figures written to", FIG)
