
from typing import Literal
from pydantic import BaseModel, Field


class Scenario(BaseModel):
    scenario_id: str
    message: str = Field(min_length=1, max_length=5000)
    source: Literal["synthetic"] = "synthetic"
    consent_to_contact: bool = False
    location_known: bool = False
