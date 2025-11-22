from pydantic import BaseModel
from typing import List, Dict

class PredictRequest(BaseModel):
    message: str

class PredictResponse(BaseModel):
    message: str
    is_clean: bool
    labels: List[str]
    probabilities: Dict[str, float]
    action: str  # block, review, warn, allow
    flagged_by_rule: bool