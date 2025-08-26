import time
from fastapi import FastAPI
from src.config import settings
from apps.projects.router import router as project_router
from apps.auth.routers import router as auth_router

router = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

@router.get('/terrible-ping')
async def terrible_ping():
    time.sleep(5)

    return {"pong":True}

@router.get('/good-ping')
def good_ping():
    time.sleep(5)
    # 'good_ping' route

    return {"pong": True}

@router.get('/perfect-ping')
async def perfect_ping():
    return {"pong": True}

router.include_router(project_router)
router.include_router(auth_router)