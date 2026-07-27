from fastapi import APIRouter

from app.engine.decision_engine import decision_engine

from app.engine.composer import composer

router = APIRouter()


@router.post("/reply")
def reply(data: dict):

    merchant = data["merchant"]

    trigger = data["trigger"]

    decision = decision_engine.decide(

        merchant,

        trigger

    )

    response = composer.compose(

        merchant,
        decision

    )

    return response