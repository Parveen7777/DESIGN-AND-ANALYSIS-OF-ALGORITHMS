"""ShopSphere Scalability Audit - CSA06 CO1
PARVEEN (192462005)
Run:  python main.py
"""
from modules import (m1_duplicates, m2_rate_limiter, m3_search,
                     m4_recommendation, m5_analytics, report_bounds, scalability)
from utils.data import load_products, ensure_sample_data


def title(text):
    print("\n" + "=" * 68 + f"\n{text}\n" + "=" * 68)


def main():
    ensure_sample_data()
    products = load_products()
    for name, module in [
        ("M1 - Duplicate-Listing Detector", m1_duplicates),
        ("M2 - API Rate Limiter", m2_rate_limiter),
        ("M3 - Product Search", m3_search),
        ("M4 - Recommendation Engine", m4_recommendation),
        ("M5 - Sales Analytics Engine", m5_analytics),
        ("Report Generator - Asymptotic Bound", report_bounds),
        ("Scalability Decision (n = 1,000,000)", scalability),
    ]:
        title(name)
        module.demo(products)


if __name__ == "__main__":
    main()
