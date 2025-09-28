from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any
from services.vision_service import VisionService

router = APIRouter()
vision_service = VisionService()

@router.post('/analyze')
async def analyze_image(file: UploadFile = File(...)) -> Dict[str, Any]:
    """Analyze uploaded image with AI models"""
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image data
        image_data = await file.read()
        
        # Analyze with vision service
        analysis = vision_service.analyze(image_data)
        
        return {
            'filename': file.filename,
            'status': 'success',
            'analysis': analysis
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis failed: {str(e)}")
