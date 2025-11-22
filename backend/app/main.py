from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models import PredictRequest, PredictResponse
from app.rule_based import rule_based_check
from app.ml_model import predict_ml

app = FastAPI(title="Vietnamese Content Moderator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict", response_model=PredictResponse)
async def predict(req: PredictRequest):
    msg = req.message.strip()
    if not msg:
        return PredictResponse(**{
            "message": msg, "is_clean": True, "labels": [], "probabilities": {},
            "action": "allow", "flagged_by_rule": False
        })
    
    rule_result = rule_based_check(msg)
    ml_result = predict_ml(msg)
    
    final_labels = []
    probs = {}
    for label in ml_result:
        prob = ml_result[label]["prob"]
        probs[label] = prob
        if rule_result.get(label, False) or prob > 0.7:
            final_labels.append(label)
    
    # Quy tắc hành động
    if rule_result["flagged"] or any(p > 0.9 for p in probs.values()):
        action = "block"
    elif any(0.6 < p <= 0.9 for p in probs.values()):
        action = "review"
    elif any(0.5 < p <= 0.6 for p in probs.values()):
        action = "warn"
    else:
        action = "allow"
    
    is_clean = action == "allow" and len(final_labels) == 0
    
    return PredictResponse(
        message=msg,
        is_clean=is_clean,
        labels=final_labels,
        probabilities=probs,
        action=action,
        flagged_by_rule=rule_result["flagged"]
    )