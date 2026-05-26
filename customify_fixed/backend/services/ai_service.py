"""
Customify AI Service
====================
• If REPLICATE_API_TOKEN is set → uses Stable Diffusion img2img (real AI)
• Otherwise                     → smart mock (color-grade + overlay) for demos

Room analysis uses pure Python + Pillow (no heavy ML dependencies needed).
"""

from __future__ import annotations  # Fix: enables | union syntax on Python 3.9+

import os, uuid, json, random, asyncio
from typing import Optional
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import requests as _req

REPLICATE_TOKEN = os.getenv("REPLICATE_API_TOKEN", "")

# ── Style prompts for Stable Diffusion ────────────────────────────────────────
STYLE_PROMPTS = {
    "modern":        "modern interior design, sleek furniture, neutral palette, clean lines, contemporary, 4k photorealistic",
    "minimalist":    "minimalist interior, white walls, sparse furniture, zen atmosphere, natural light, 8k render",
    "bohemian":      "bohemian interior, colorful textiles, rattan furniture, plants, warm earthy tones, eclectic cozy",
    "scandinavian":  "scandinavian interior, light wood, hygge atmosphere, cozy textures, white and beige, functional furniture",
    "luxury":        "luxury interior design, marble surfaces, gold accents, velvet furniture, crystal chandelier, premium 4k",
    "industrial":    "industrial interior, exposed brick, metal pipes, concrete floor, Edison bulbs, loft aesthetic",
    "rustic":        "rustic farmhouse interior, wooden beams, stone walls, warm tones, vintage furniture, cozy cottage",
}

ROOM_TYPES = ["living_room", "bedroom", "kitchen", "dining_room", "bathroom", "home_office"]

FURNITURE_MAP = {
    "living_room":  ["Sofa", "Coffee Table", "TV Unit", "Bookshelf", "Armchair", "Floor Lamp", "Area Rug", "Side Table"],
    "bedroom":      ["Bed Frame", "Wardrobe", "Nightstand", "Dresser", "Study Desk", "Bedside Lamp", "Mirror"],
    "kitchen":      ["Dining Table", "Dining Chairs", "Kitchen Island", "Bar Stools", "Pendant Light", "Cabinet Set"],
    "dining_room":  ["Dining Table", "Dining Chairs", "Sideboard", "Chandelier", "Area Rug", "Wall Art"],
    "bathroom":     ["Vanity Unit", "Mirror Cabinet", "Shower Enclosure", "Bathtub", "Towel Rack", "Storage Shelf"],
    "home_office":  ["Desk", "Ergonomic Chair", "Bookshelf", "Monitor Stand", "Filing Cabinet", "Desk Lamp"],
}

# ── Style colour grading for mock ─────────────────────────────────────────────
STYLE_GRADE = {
    "modern":        {"hue": (200, 210, 220), "alpha": 40, "sat": 1.05, "bright": 1.08},
    "minimalist":    {"hue": (245, 242, 235), "alpha": 35, "sat": 0.80, "bright": 1.12},
    "bohemian":      {"hue": (180, 130, 80),  "alpha": 55, "sat": 1.35, "bright": 1.02},
    "scandinavian":  {"hue": (220, 210, 195), "alpha": 45, "sat": 0.90, "bright": 1.10},
    "luxury":        {"hue": (160, 140, 100), "alpha": 50, "sat": 1.15, "bright": 0.98},
    "industrial":    {"hue": (100, 95,  105), "alpha": 60, "sat": 0.75, "bright": 0.95},
    "rustic":        {"hue": (170, 135, 100), "alpha": 55, "sat": 1.20, "bright": 1.00},
}


def _detect_room_type(image_path: str, hint: Optional[str]) -> str:
    if hint and hint in ROOM_TYPES:
        return hint
    try:
        img = Image.open(image_path).convert("RGB")
        w, h = img.size
        ratio = w / h
        upper = img.crop((0, 0, w, h // 3))
        lower = img.crop((0, h * 2 // 3, w, h))
        upper_bright = sum(upper.getpixel((w // 2, h // 6))) / 3
        lower_bright = sum(lower.getpixel((w // 2, h // 6 * 5))) / 3
        if ratio > 1.6:
            return random.choice(["living_room", "bedroom"])
        elif lower_bright > 180:
            return random.choice(["kitchen", "bathroom"])
        else:
            return random.choice(ROOM_TYPES)
    except Exception:
        return "living_room"


def _estimate_dimensions(image_path: str):
    """Returns (width_m, height_m) tuple."""
    try:
        img = Image.open(image_path)
        w, h = img.size
        room_w = round(3.5 + (w / 1920) * 2.5, 1)
        room_h = round(3.0 + (h / 1080) * 1.5, 1)
        return max(3.0, min(room_w, 7.0)), max(2.5, min(room_h, 5.0))
    except Exception:
        return 4.5, 3.5


def _detect_furniture(room_type: str):
    pool = FURNITURE_MAP.get(room_type, FURNITURE_MAP["living_room"])
    n = random.randint(4, len(pool))
    return random.sample(pool, n)


def _mock_generate(image_path: str, style: str, design_id: int) -> str:
    """Smart mock: apply colour grade + vignette + watermark label."""
    grade = STYLE_GRADE.get(style, STYLE_GRADE["modern"])
    try:
        img = Image.open(image_path).convert("RGBA")
        img.thumbnail((900, 900), Image.LANCZOS)

        base = img.filter(ImageFilter.GaussianBlur(radius=0.8))

        r, g, b = grade["hue"]
        overlay = Image.new("RGBA", base.size, (r, g, b, grade["alpha"]))
        composited = Image.alpha_composite(base, overlay).convert("RGB")

        composited = ImageEnhance.Color(composited).enhance(grade["sat"])
        composited = ImageEnhance.Brightness(composited).enhance(grade["bright"])
        composited = ImageEnhance.Sharpness(composited).enhance(1.4)

        vw, vh = composited.size
        vignette = Image.new("RGBA", (vw, vh), (0, 0, 0, 0))
        vd = ImageDraw.Draw(vignette)
        steps = 30
        for i in range(steps):
            margin = i * min(vw, vh) // (steps * 2)
            alpha  = int(80 * (1 - i / steps))
            vd.rectangle([margin, margin, vw - margin, vh - margin],
                         outline=(0, 0, 0, alpha), width=2)
        composited = Image.alpha_composite(composited.convert("RGBA"), vignette).convert("RGB")

        draw = ImageDraw.Draw(composited)
        bar_h = 32
        draw.rectangle([0, vh - bar_h, vw, vh], fill=(10, 10, 20))
        label = f"Customify AI  ·  {style.title()} Style  ·  AI-Generated Preview"
        draw.text((10, vh - bar_h + 8), label, fill=(180, 140, 255))

        os.makedirs("outputs", exist_ok=True)
        out_path = f"outputs/gen_{design_id}_{uuid.uuid4().hex[:8]}.jpg"
        composited.save(out_path, "JPEG", quality=92)
        return out_path
    except Exception as e:
        print(f"[Mock] Error: {e}")
        out_path = f"outputs/fallback_{design_id}.jpg"
        try:
            Image.open(image_path).save(out_path)
        except Exception:
            pass
        return out_path


def _replicate_generate(image_path: str, style: str) -> str:
    """Generate via Replicate Stable Diffusion img2img API."""
    import base64
    with open(image_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()

    prompt = STYLE_PROMPTS.get(style, STYLE_PROMPTS["modern"])
    full_prompt = (
        f"interior design photograph, {prompt}, "
        "same room layout, photorealistic, professional photography, "
        "high resolution, 8k uhd"
    )

    payload = {
        "version": "15a3689ee13b0d2616e98820eca31d4af4a36d80",
        "input": {
            "image":           f"data:image/jpeg;base64,{img_b64}",
            "prompt":          full_prompt,
            "negative_prompt": "blurry, distorted, cartoon, painting, unrealistic, low quality",
            "prompt_strength": 0.65,
            "num_inference_steps": 30,
            "guidance_scale":  7.5,
        }
    }
    headers = {
        "Authorization": f"Token {REPLICATE_TOKEN}",
        "Content-Type":  "application/json",
    }

    r = _req.post("https://api.replicate.com/v1/predictions",
                  json=payload, headers=headers, timeout=30)
    r.raise_for_status()
    pred = r.json()
    pred_id = pred["id"]

    for _ in range(60):
        import time; time.sleep(2)
        poll = _req.get(f"https://api.replicate.com/v1/predictions/{pred_id}",
                        headers=headers, timeout=15)
        poll.raise_for_status()
        data = poll.json()
        if data["status"] == "succeeded":
            url = data["output"][0] if isinstance(data["output"], list) else data["output"]
            resp = _req.get(url, timeout=30)
            out_path = f"outputs/gen_replicate_{uuid.uuid4().hex[:8]}.jpg"
            os.makedirs("outputs", exist_ok=True)
            with open(out_path, "wb") as f:
                f.write(resp.content)
            return out_path
        elif data["status"] == "failed":
            raise RuntimeError(f"Replicate failed: {data.get('error')}")

    raise TimeoutError("Replicate prediction timed out")


async def analyze_and_design(
    image_path: str,
    style: str,
    room_type_hint: Optional[str],
    design_id: int
) -> dict:
    """Full pipeline: analyse image → generate redesign."""
    await asyncio.sleep(0)  # yield control

    room_type      = _detect_room_type(image_path, room_type_hint)
    width, height  = _estimate_dimensions(image_path)
    detected_items = _detect_furniture(room_type)

    if REPLICATE_TOKEN.strip():
        try:
            generated = _replicate_generate(image_path, style)
            print(f"[AI] Replicate generation SUCCESS → {generated}")
        except Exception as e:
            print(f"[AI] Replicate failed ({e}), falling back to mock")
            generated = _mock_generate(image_path, style, design_id)
    else:
        print("[AI] No REPLICATE_API_TOKEN — using smart mock")
        generated = _mock_generate(image_path, style, design_id)

    return {
        "generated_image": generated,
        "room_type":        room_type,
        "width_est":        width,
        "height_est":       height,
        "detected_items":   detected_items,
    }
