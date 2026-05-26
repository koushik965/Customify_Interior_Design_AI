from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from models.database import get_db, Design
from routers.auth import get_current_user
from services.blueprint_service import generate_blueprint

router = APIRouter()

@router.get("/generate/{design_id}")
def get_blueprint(design_id: int, db: Session = Depends(get_db),
                  current_user=Depends(get_current_user)):
    d = db.query(Design).filter(
        Design.id == design_id, Design.user_id == current_user.id).first()
    if not d:
        raise HTTPException(404, "Design not found")
    if d.status != "completed":
        raise HTTPException(400, "Design not ready yet")

    path = generate_blueprint(
        design_id = d.id,
        room_type = d.room_type  or "living_room",
        width     = d.width_est  or 4.5,
        height    = d.height_est or 3.5,
        style     = d.style      or "modern",
    )
    return FileResponse(
        path,
        media_type = "application/pdf",
        filename   = f"Customify_Blueprint_Design_{design_id}.pdf",
    )
