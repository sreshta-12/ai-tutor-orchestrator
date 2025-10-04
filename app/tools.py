from app.models import NoteMakerInput, FlashcardInput, ConceptExplainerInput
from typing import Dict, Any
import time

# Mock implementations of the tools specified in Task 2.
# They validate the input using Pydantic models and return deterministic mock outputs.

def note_maker(input_payload: Dict[str, Any]) -> Dict[str, Any]:
    payload = NoteMakerInput(**input_payload)
    # create a short mock note using fields
    content = f"Notes on {payload.topic} (depth={payload.desired_depth})\n"
    content += "- Key idea 1\n- Key idea 2\n"
    if payload.include_examples:
        content += "Examples:\n1) Example A\n"
    return {"tool":"note_maker","topic":payload.topic,"notes":content}

def flashcard_maker(input_payload: Dict[str, Any]) -> Dict[str, Any]:
    payload = FlashcardInput(**input_payload)
    cards = []
    for i in range(1, payload.count+1):
        q = f"Q{i}: What is {payload.topic} concept part {i}?"
        a = f"A{i}: Short answer for {payload.topic} part {i}."
        cards.append({"q": q, "a": a if payload.include_answers else None})
    return {"tool":"flashcard","topic":payload.topic,"count":payload.count,"cards":cards}

def concept_explainer(input_payload: Dict[str, Any]) -> Dict[str, Any]:
    payload = ConceptExplainerInput(**input_payload)
    expl = f"Explaining {payload.concept} for {payload.audience_level}:\n1) Intuition\n2) Formal definition\n"
    return {"tool":"concept_explainer","concept":payload.concept,"explanation":expl}
