from fastapi import APIRouter
from models.schemas import EligibilityResponse

router = APIRouter()

@router.get("/", response_model=EligibilityResponse)
async def check_eligibility(age: int, is_citizen: bool = True):
    if age < 0 or age > 120:
        return EligibilityResponse(eligible=False, reason="Invalid age provided.")
    if not is_citizen:
        return EligibilityResponse(
            eligible=False, reason="Only Indian citizens can register to vote.",
            next_steps=["Verify your citizenship status"]
        )
    if age < 18:
        return EligibilityResponse(
            eligible=False,
            reason=f"You must be 18 to vote. {18-age} more year(s) to go.",
            next_steps=[
                "Mark your 18th birthday on the calendar",
                "Register as soon as you turn 18 at voters.eci.gov.in",
                "Qualifying date is January 1st of the enrollment year"
            ]
        )
    return EligibilityResponse(
        eligible=True,
        reason="You are eligible to vote in Indian elections!",
        next_steps=[
            "Check if already registered at voters.eci.gov.in",
            "If not, fill Form 6 to register",
            "Gather documents: age proof, address proof, photo",
            "Complete registration before the deadline"
        ]
    )
