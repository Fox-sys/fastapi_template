from fastapi import APIRouter

# Root router — domain-specific sub-routers will be included here later.
# Example:
#   from template.presentation.api.v1.videos import router as videos_router
#   main_router.include_router(videos_router, prefix="/v1/videos", tags=["videos"])
main_router = APIRouter()
