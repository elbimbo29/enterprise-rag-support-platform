from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/debug", tags=["Debug"])


@router.get("/http-error")
def http_error():
    raise HTTPException(
        status_code=404,
        detail="This is a sample HTTP exception.",
    )


@router.get("/crash")
def crash():
    raise RuntimeError("Simulated server failure")