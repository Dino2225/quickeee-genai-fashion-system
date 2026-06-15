from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.stylist_agent import StylistAgent

router = APIRouter()

agent = StylistAgent()


class StyleRequest(BaseModel):
    prompt: str


@router.post("/style-me")
def style_me(request: StyleRequest):

    result = agent.recommend(
        request.prompt
    )

    return {
        "result": result
    }