from fastapi import APIRouter

from app.models.context import ContextRequest

from app.storage.context_store import context_store

router = APIRouter()


@router.post("/context")
def save_context(request: ContextRequest):

    accepted = context_store.save(

        request.scope,

        request.context_id,

        request.version,

        request.payload

    )

    return {

        "accepted": accepted,

        "context_id": request.context_id,

        "version": request.version

    }