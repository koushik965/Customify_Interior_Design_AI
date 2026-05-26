"""Product Recommendation Service — curated catalogue with real e-commerce links."""

CATALOGUE = {
    "living_room": {
        "modern": [
            {"name": "Milano 3-Seater Sofa",       "category": "Sofa",     "pmin": 28000,  "pmax": 75000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=modern+sofa"},
            {"name": "Glass Coffee Table",           "category": "Table",    "pmin": 7500,   "pmax": 22000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=glass+coffee+table"},
            {"name": "Floating TV Unit — White",     "category": "TV Unit",  "pmin": 11000,  "pmax": 32000,
             "img": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=floating+tv+unit"},
            {"name": "Arc Floor Lamp — Matte Black", "category": "Lighting", "pmin": 3200,   "pmax": 9500,
             "img": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=arc+floor+lamp"},
            {"name": "Geometric Area Rug 5×7",       "category": "Rug",      "pmin": 4500,   "pmax": 14000,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=modern+area+rug"},
        ],
        "luxury": [
            {"name": "Italian Velvet Chesterfield",  "category": "Sofa",     "pmin": 120000, "pmax": 380000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.pepperfry.com/search?q=luxury+velvet+sofa"},
            {"name": "Marble Coffee Table — Gold Legs","category": "Table",   "pmin": 35000,  "pmax": 95000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=marble+coffee+table"},
            {"name": "Crystal Chandelier 8-Light",   "category": "Lighting", "pmin": 18000,  "pmax": 65000,
             "img": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=crystal+chandelier"},
            {"name": "Persian Silk Rug 8×10",        "category": "Rug",      "pmin": 45000,  "pmax": 160000,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.amazon.in/s?k=persian+rug"},
        ],
        "minimalist": [
            {"name": "Linen 3-Seater Sofa — Beige",  "category": "Sofa",     "pmin": 22000,  "pmax": 58000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=linen+sofa"},
            {"name": "Solid Oak Coffee Table",        "category": "Table",    "pmin": 6500,   "pmax": 18000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=oak+coffee+table"},
            {"name": "Floating Shelf Unit — White",   "category": "Storage",  "pmin": 3200,   "pmax": 9500,
             "img": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=floating+shelf"},
        ],
        "bohemian": [
            {"name": "Rattan Accent Chair",          "category": "Chair",    "pmin": 5500,   "pmax": 18000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=rattan+chair"},
            {"name": "Macrame Wall Hanging — Large", "category": "Decor",    "pmin": 800,    "pmax": 3500,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.amazon.in/s?k=macrame+wall+hanging"},
            {"name": "Boho Patterned Rug 5×7",      "category": "Rug",      "pmin": 3500,   "pmax": 12000,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=bohemian+rug"},
        ],
        "scandinavian": [
            {"name": "Nordic 3-Seater — Light Grey",  "category": "Sofa",    "pmin": 25000,  "pmax": 68000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=scandinavian+sofa"},
            {"name": "Birchwood Coffee Table",        "category": "Table",   "pmin": 6000,   "pmax": 16000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=birchwood+coffee+table"},
            {"name": "Hygge Knit Throw Blanket",      "category": "Textile", "pmin": 1200,   "pmax": 4500,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=knit+throw+blanket"},
        ],
        "industrial": [
            {"name": "Leather Industrial Sofa",      "category": "Sofa",    "pmin": 30000,  "pmax": 85000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=industrial+leather+sofa"},
            {"name": "Steel & Wood Coffee Table",    "category": "Table",   "pmin": 7000,   "pmax": 20000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=industrial+coffee+table"},
        ],
        "rustic": [
            {"name": "Farmhouse Linen Sofa",         "category": "Sofa",    "pmin": 20000,  "pmax": 55000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=farmhouse+sofa"},
            {"name": "Reclaimed Wood Coffee Table",  "category": "Table",   "pmin": 6000,   "pmax": 18000,
             "img": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=reclaimed+wood+table"},
        ],
    },
    "bedroom": {
        "modern": [
            {"name": "Platform King Bed Frame",      "category": "Bed",       "pmin": 22000,  "pmax": 68000,
             "img": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=platform+king+bed"},
            {"name": "Sliding Door Wardrobe — White","category": "Wardrobe",  "pmin": 24000,  "pmax": 72000,
             "img": "https://images.unsplash.com/photo-1558997519-83ea9252edf8?w=320&q=80",
             "url": "https://www.amazon.in/s?k=sliding+wardrobe"},
            {"name": "Floating Nightstand — Pair",   "category": "Nightstand","pmin": 3500,   "pmax": 11000,
             "img": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=floating+nightstand"},
            {"name": "LED Touch Bedside Lamp",       "category": "Lighting",  "pmin": 1200,   "pmax": 5500,
             "img": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=320&q=80",
             "url": "https://www.amazon.in/s?k=led+bedside+lamp"},
        ],
    },
    "home_office": {
        "modern": [
            {"name": "Height-Adjustable Desk 140cm", "category": "Desk",       "pmin": 12000,  "pmax": 35000,
             "img": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=adjustable+standing+desk"},
            {"name": "Ergonomic Mesh Chair",         "category": "Chair",      "pmin": 8000,   "pmax": 28000,
             "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=320&q=80",
             "url": "https://www.amazon.in/s?k=ergonomic+mesh+chair"},
            {"name": "Monitor Arm Dual",             "category": "Accessory",  "pmin": 2500,   "pmax": 8500,
             "img": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=320&q=80",
             "url": "https://www.amazon.in/s?k=dual+monitor+arm"},
            {"name": "5-Shelf Bookcase — Dark Oak",  "category": "Storage",    "pmin": 5500,   "pmax": 16000,
             "img": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=320&q=80",
             "url": "https://www.flipkart.com/search?q=5+shelf+bookcase"},
        ],
    },
}

def get_products(style: str, room_type: str, budget: str) -> list:
    room_cat   = CATALOGUE.get(room_type, CATALOGUE["living_room"])
    style_list = room_cat.get(style, room_cat.get("modern", []))

    out = []
    for p in style_list:
        mn, mx = p["pmin"], p["pmax"]
        if budget == "budget"  and mx > 18000: continue
        if budget == "premium" and mn < 20000: continue
        out.append({
            "name":        p["name"],
            "category":    p["category"],
            "price_min":   mn,
            "price_max":   mx,
            "price_label": f"₹{mn:,} – ₹{mx:,}",
            "image_url":   p["img"],
            "buy_url":     p["url"],
            "platform":    "Amazon" if "amazon" in p["url"] else "Flipkart",
        })
    return out if out else style_list[:4]
