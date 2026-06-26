from fastapi import APIRouter,UploadFile,File
from app.services.review_service import ReviewService
router=APIRouter()
@router.post('/review')
async def review(files:list[UploadFile]=File(...)):
    return await ReviewService().review(files)
