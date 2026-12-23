from pathlib import Path
from typing import List, Literal
import re

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(
    title="SentinelAI API",
    description="Academic prototype for transparent suspicious-message analysis.",
    version="0.1.0",
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


class AnalyzeRequest(BaseModel):
    message: str = Field(min_length=3, max_length=5000)
    language: Literal["en", "kn", "hi", "auto"] = "en"


class Indicator(BaseModel):
    name: str
    explanation: str


class AnalyzeResponse(BaseModel):
    category: Literal["Likely suspicious", "Needs review", "No obvious warning detected"]
    risk_level: Literal["High", "Medium", "Low"]
    indicators: List[Indicator]
    safe_actions: List[str]
    limitations: List[str]
    detector: str


PATTERNS = [
    (
        "credential_request",
        re.compile(r"\b(password|passcode|otp|one[- ]time password|pin|cvv|card number|login details)\b", re.I),
        "The message mentions sensitive credentials or authentication information. Legitimate organisations should not ask you to disclose passwords or OTPs in a message.",
        2,
    ),
    (
        "urgent_threat",
        re.compile(r"\b(immediately|urgent|within \d+ hours?|account.{0,20}(blocked|suspended|closed)|will be blocked|act now)\b", re.I),
        "The message uses urgency or a threat to pressure the recipient into acting quickly.",
        2,
    ),
    (
        "money_or_prize",
        re.compile(r"\b(prize|winner|won|cash reward|claim.{0,20}(money|reward)|payment|transfer money|refund)\b", re.I),
        "The message refers to a prize, reward, refund, or money transfer. These themes can occur in scams, but are not proof by themselves.",
        1,
    ),
    (
        "link_present",
        re.compile(r"(https?://|www\.)\S+", re.I),
        "A URL is present. Its presence alone does not prove maliciousness. Do not open an unexpected link; verify the destination independently.",
        1,
    ),
    (
        "identity_impersonation",
        re.compile(r"\b(bank|tax department|police|government|courier|support team|customer care)\b", re.I),
        "The message refers to an organisation or authority. Check the sender through an independently obtained official contact channel.",
        1,
    ),
]

SAFE_ACTIONS = [
    "Do not share passwords, OTPs, PINs, CVVs, or recovery codes.",
    "Do not click unexpected links or open unexpected attachments.",
    "Contact the organisation using its official app, website typed manually, or a phone number from a trusted source.",
    "If you already shared credentials, contact the relevant provider immediately and change affected credentials using its official channel.",
]

LIMITATIONS = [
    "This prototype uses simple text patterns, not a trained or validated phishing model.",
    "It does not inspect sender identity, email headers, DNS, website content, or attachments.",
    "A low-risk result does not prove that a message or URL is safe.",
    "The current baseline is designed primarily for English text; other languages require dedicated evaluation.",
]


def analyse_text(message: str) -> AnalyzeResponse:
    found = []
    score = 0

    for name, pattern, explanation, weight in PATTERNS:
        if pattern.search(message):
            found.append(Indicator(name=name, explanation=explanation))
            score += weight

    if score >= 4:
        risk = "High"
        category = "Likely suspicious"
    elif score >= 2:
        risk = "Medium"
        category = "Needs review"
    else:
        risk = "Low"
        category = "No obvious warning detected"

    if not found:
        found.append(
            Indicator(
                name="no_rule_match",
                explanation="The baseline did not detect any of its configured warning patterns. This is not evidence that the message is safe.",
            )
        )

    return AnalyzeResponse(
        category=category,
        risk_level=risk,
        indicators=found,
        safe_actions=SAFE_ACTIONS,
        limitations=LIMITATIONS,
        detector="transparent-rule-baseline-v0.1",
    )


@app.get("/health")
def health():
    return {"status": "ok", "project": "SentinelAI", "version": "0.1.0"}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    return analyse_text(request.message)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")
