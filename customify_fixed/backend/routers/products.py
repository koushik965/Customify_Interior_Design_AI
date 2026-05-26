from fastapi import APIRouter, Query
from services.product_service import get_products

router = APIRouter()

@router.get("/recommendations")
def recommendations(
    style:     str = Query("modern"),
    room_type: str = Query("living_room"),
    budget:    str = Query("mid"),      # budget | mid | premium
):
    items = get_products(style, room_type, budget)
    return {"products": items, "count": len(items)}

@router.get("/styles")
def list_styles():
    return {"styles": [
        {"id": "modern",       "label": "Modern",       "emoji": "🏙"},
        {"id": "minimalist",   "label": "Minimalist",   "emoji": "⬜"},
        {"id": "bohemian",     "label": "Bohemian",     "emoji": "🌿"},
        {"id": "scandinavian", "label": "Scandinavian", "emoji": "🪵"},
        {"id": "luxury",       "label": "Luxury",       "emoji": "✨"},
        {"id": "industrial",   "label": "Industrial",   "emoji": "🔩"},
        {"id": "rustic",       "label": "Rustic",       "emoji": "🪨"},
    ]}
