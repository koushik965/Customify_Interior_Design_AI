"""
Cost Estimation Service
Itemized INR pricing for detected furniture across 3 budget tiers.
"""

# (budget_min, budget_max, mid_min, mid_max, premium_min, premium_max)  ₹ INR
PRICE_DB = {
    "sofa":              (8_000,  22_000,  22_000,  75_000,   75_000,  3_00_000),
    "sofa set":          (12_000, 35_000,  35_000,  1_20_000, 1_20_000,5_00_000),
    "coffee table":      (2_500,  8_000,   8_000,   25_000,   25_000,  80_000),
    "tv unit":           (3_500,  12_000,  12_000,  35_000,   35_000,  1_20_000),
    "bookshelf":         (2_500,  8_000,   8_000,   22_000,   22_000,  70_000),
    "armchair":          (4_000,  12_000,  12_000,  35_000,   35_000,  1_20_000),
    "floor lamp":        (800,    3_000,   3_000,   10_000,   10_000,  40_000),
    "area rug":          (1_500,  6_000,   6_000,   18_000,   18_000,  70_000),
    "side table":        (1_200,  4_000,   4_000,   12_000,   12_000,  45_000),
    "bed frame":         (10_000, 28_000,  28_000,  80_000,   80_000,  2_50_000),
    "wardrobe":          (8_000,  25_000,  25_000,  65_000,   65_000,  2_00_000),
    "nightstand":        (1_500,  5_000,   5_000,   15_000,   15_000,  50_000),
    "dresser":           (5_000,  15_000,  15_000,  40_000,   40_000,  1_20_000),
    "study desk":        (3_000,  10_000,  10_000,  30_000,   30_000,  1_00_000),
    "desk":              (3_000,  10_000,  10_000,  30_000,   30_000,  1_00_000),
    "bedside lamp":      (500,    2_000,   2_000,   7_000,    7_000,   28_000),
    "mirror":            (1_000,  4_000,   4_000,   12_000,   12_000,  45_000),
    "dining table":      (8_000,  25_000,  25_000,  75_000,   75_000,  2_50_000),
    "dining chairs":     (1_500,  5_000,   5_000,   15_000,   15_000,  55_000),
    "kitchen island":    (5_000,  15_000,  15_000,  45_000,   45_000,  1_50_000),
    "bar stools":        (1_200,  4_000,   4_000,   14_000,   14_000,  50_000),
    "pendant light":     (1_000,  4_000,   4_000,   15_000,   15_000,  60_000),
    "cabinet set":       (10_000, 30_000,  30_000,  80_000,   80_000,  2_50_000),
    "sideboard":         (5_000,  15_000,  15_000,  40_000,   40_000,  1_20_000),
    "chandelier":        (3_000,  12_000,  12_000,  40_000,   40_000,  1_50_000),
    "wall art":          (500,    2_000,   2_000,   8_000,    8_000,   35_000),
    "vanity unit":       (6_000,  18_000,  18_000,  50_000,   50_000,  1_50_000),
    "mirror cabinet":    (3_000,  8_000,   8_000,   22_000,   22_000,  75_000),
    "shower enclosure":  (8_000,  22_000,  22_000,  60_000,   60_000,  2_00_000),
    "bathtub":           (15_000, 40_000,  40_000,  1_00_000, 1_00_000,3_00_000),
    "towel rack":        (500,    2_000,   2_000,   6_000,    6_000,   22_000),
    "storage shelf":     (1_500,  5_000,   5_000,   15_000,   15_000,  50_000),
    "ergonomic chair":   (4_000,  12_000,  12_000,  35_000,   35_000,  1_20_000),
    "monitor stand":     (500,    2_000,   2_000,   7_000,    7_000,   28_000),
    "filing cabinet":    (2_500,  7_000,   7_000,   20_000,   20_000,  65_000),
    "desk lamp":         (500,    2_000,   2_000,   7_000,    7_000,   25_000),
}

STYLE_MUL = {
    "modern":       1.0,
    "minimalist":   0.9,
    "bohemian":     0.85,
    "scandinavian": 1.0,
    "luxury":       2.8,
    "industrial":   1.1,
    "rustic":       0.95,
}

BUY_LINKS = {
    "sofa":             "https://www.flipkart.com/search?q=sofa+set",
    "coffee table":     "https://www.amazon.in/s?k=coffee+table",
    "tv unit":          "https://www.flipkart.com/search?q=tv+unit",
    "bookshelf":        "https://www.amazon.in/s?k=bookshelf",
    "armchair":         "https://www.flipkart.com/search?q=armchair",
    "floor lamp":       "https://www.amazon.in/s?k=floor+lamp",
    "area rug":         "https://www.flipkart.com/search?q=area+rug",
    "bed frame":        "https://www.flipkart.com/search?q=bed+frame",
    "wardrobe":         "https://www.amazon.in/s?k=wardrobe",
    "nightstand":       "https://www.amazon.in/s?k=nightstand",
    "dresser":          "https://www.flipkart.com/search?q=dresser",
    "study desk":       "https://www.flipkart.com/search?q=study+desk",
    "desk":             "https://www.amazon.in/s?k=office+desk",
    "dining table":     "https://www.flipkart.com/search?q=dining+table",
    "dining chairs":    "https://www.amazon.in/s?k=dining+chair",
    "chandelier":       "https://www.flipkart.com/search?q=chandelier",
    "mirror":           "https://www.amazon.in/s?k=decorative+mirror",
    "ergonomic chair":  "https://www.amazon.in/s?k=ergonomic+chair",
}

def _find_price(item_name: str) -> tuple:
    key = item_name.lower().strip()
    if key in PRICE_DB:
        return PRICE_DB[key]
    for k in PRICE_DB:
        if k in key or key in k:
            return PRICE_DB[k]
    return (1_500, 6_000, 6_000, 20_000, 20_000, 65_000)

def estimate_cost(detected_items: list, style: str) -> dict:
    mul = STYLE_MUL.get(style, 1.0)
    items_out = []
    totals = {"budget": [0, 0], "mid_range": [0, 0], "premium": [0, 0]}

    for item in detected_items:
        p = _find_price(item)
        b  = [int(p[0]*mul), int(p[1]*mul)]
        m  = [int(p[2]*mul), int(p[3]*mul)]
        pr = [int(p[4]*mul), int(p[5]*mul)]

        totals["budget"][0]   += b[0];  totals["budget"][1]   += b[1]
        totals["mid_range"][0]+= m[0];  totals["mid_range"][1]+= m[1]
        totals["premium"][0]  += pr[0]; totals["premium"][1]  += pr[1]

        key = item.lower()
        buy_link = BUY_LINKS.get(key, f"https://www.amazon.in/s?k={item.replace(' ', '+')}")
        items_out.append({
            "item":     item,
            "buy_link": buy_link,
            "budget":   {"min": b[0],  "max": b[1]},
            "mid_range":{"min": m[0],  "max": m[1]},
            "premium":  {"min": pr[0], "max": pr[1]},
        })

    def fmt(mn, mx):
        return f"₹{mn:,} – ₹{mx:,}"

    return {
        "currency": "INR",
        "items":    items_out,
        "totals": {
            "budget":    {"min": totals["budget"][0],    "max": totals["budget"][1],
                          "label": fmt(*totals["budget"])},
            "mid_range": {"min": totals["mid_range"][0], "max": totals["mid_range"][1],
                          "label": fmt(*totals["mid_range"])},
            "premium":   {"min": totals["premium"][0],   "max": totals["premium"][1],
                          "label": fmt(*totals["premium"])},
        }
    }
