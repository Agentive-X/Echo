from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


class CampaignSection(BaseModel):
    heading: str
    text: str


class DemoCampaign(BaseModel):
    demo_id: str
    brand_label: str
    campaign_label: str
    sections: list[CampaignSection]
    limitations: list[str]


DEMO_CAMPAIGN = DemoCampaign(
    demo_id="echo-synthetic-001",
    brand_label="Fictional Example Brand",
    campaign_label="A little room to explore",
    sections=[
        CampaignSection(
            heading="Campaign idea",
            text="Invite people to make space for curiosity and creative moments.",
        ),
        CampaignSection(
            heading="Generic draft copy",
            text=(
                "A little room to explore, create, and reconnect with the "
                "things that inspire you."
            ),
        ),
        CampaignSection(
            heading="Review status",
            text="Draft only. No channel has been selected or connected.",
        ),
    ],
    limitations=[
        "This is a fixed synthetic example, not generated from a brand brief.",
        "It is not based on real product facts and contains no verified claims.",
        "No channel-specific adaptation, analytics, AI, or publishing is implemented.",
    ],
)

app = FastAPI(
    title="Echo Synthetic Demo API",
    version="0.1.0",
    description="Local-only API returning one fixed fictional campaign example.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_methods=["GET"],
    allow_headers=["Content-Type"],
)


@app.get("/healthz")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/demo-campaign", response_model=DemoCampaign)
def get_demo_campaign() -> DemoCampaign:
    return DEMO_CAMPAIGN
