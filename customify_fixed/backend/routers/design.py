from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import Optional
import os, sys, uuid, shutil, json
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from models.database import get_db, Design, init_db
from routers.auth import get_current_user
from services.ai_service import analyze_and_design
from services.cost_service import estimate_cost

router = APIRouter()
init_db()

STYLES    = ["modern","minimalist","bohemian","scandinavian","luxury","industrial","rustic"]
ROOM_TYPES= ["living_room","bedroom","kitchen","dining_room","bathroom","home_office"]
ALLOWED   = {"image/jpeg","image/jpg","image/png","image/webp"}

os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)


@router.post("/generate")
async def generate_design(
    file:      UploadFile     = File(...),
    style:     str            = Form("modern"),
    room_type: Optional[str]  = Form(None),
    db:        Session        = Depends(get_db),
    current_user              = Depends(get_current_user),
):
    # Validate style
    if style not in STYLES:
        raise HTTPException(400, f"Style must be one of {STYLES}")

    # Validate content type — also check extension as fallback
    ct = (file.content_type or "").lower()
    ext = (file.filename or "img.jpg").rsplit(".", 1)[-1].lower()
    ext_map = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
    if ct not in ALLOWED:
        # Fallback: trust extension if content-type header is wrong/missing
        ct = ext_map.get(ext, ct)
    if ct not in ALLOWED:
        raise HTTPException(400, "Only JPEG, PNG, WebP images are accepted")

    safe_ext  = ext if ext in ("jpg","jpeg","png","webp") else "jpg"
    filename  = f"{uuid.uuid4().hex}.{safe_ext}"
    upload_p  = os.path.join("uploads", filename)

    # Fix: use context manager so file handle is always closed
    with open(upload_p, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Create DB record
    design = Design(
        user_id        = current_user.id,
        original_image = upload_p,
        style          = style,
        room_type      = room_type,
        status         = "processing",
    )
    db.add(design); db.commit(); db.refresh(design)

    try:
        result = await analyze_and_design(upload_p, style, room_type, design.id)
    except Exception as e:
        design.status    = "failed"
        design.error_msg = str(e)
        db.commit()
        raise HTTPException(500, f"AI generation failed: {e}")

    # Persist results
    design.generated_image = result["generated_image"]
    design.room_type       = result["room_type"]
    design.width_est       = result["width_est"]
    design.height_est      = result["height_est"]
    design.detected_items  = json.dumps(result["detected_items"])
    design.status          = "completed"
    db.commit(); db.refresh(design)

    cost = estimate_cost(result["detected_items"], style)

    return {
        "design_id":       design.id,
        "original_image":  f"/uploads/{filename}",
        "generated_image": f"/{result['generated_image']}",
        "room_type":       result["room_type"],
        "dimensions": {
            "width_m":  result["width_est"],
            "height_m": result["height_est"],
            "area_sqm": round(result["width_est"] * result["height_est"], 2),
        },
        "detected_items":  result["detected_items"],
        "style":           style,
        "cost_estimate":   cost,
    }


@router.get("/history")
def history(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    rows = (db.query(Design)
              .filter(Design.user_id == current_user.id)
              .order_by(Design.created_at.desc())
              .all())
    return [_fmt(d) for d in rows]


@router.get("/{design_id}")
def get_design(design_id: int, db: Session = Depends(get_db),
               current_user=Depends(get_current_user)):
    d = db.query(Design).filter(
        Design.id == design_id, Design.user_id == current_user.id).first()
    if not d:
        raise HTTPException(404, "Design not found")
    return _fmt(d)


@router.delete("/{design_id}")
def delete_design(design_id: int, db: Session = Depends(get_db),
                  current_user=Depends(get_current_user)):
    d = db.query(Design).filter(
        Design.id == design_id, Design.user_id == current_user.id).first()
    if not d:
        raise HTTPException(404, "Design not found")
    db.delete(d); db.commit()
    return {"message": "Deleted"}


def _fmt(d: Design) -> dict:
    return {
        "id":              d.id,
        "original_image":  f"/{d.original_image}" if d.original_image else None,
        "generated_image": f"/{d.generated_image}" if d.generated_image else None,
        "style":           d.style,
        "room_type":       d.room_type,
        "status":          d.status,
        "width_est":       d.width_est,
        "height_est":      d.height_est,
        "detected_items":  json.loads(d.detected_items) if d.detected_items else [],
        "created_at":      d.created_at.isoformat() if d.created_at else None,
    }
