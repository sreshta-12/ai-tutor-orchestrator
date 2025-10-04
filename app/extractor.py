from typing import List, Dict, Any
from app.models import UserInfo
import re

# Simple rule-based extractor that maps a user's message and chat history
# into a tool selection and a validated tool input dict.

def infer_difficulty_from_mastery(mastery: str) -> str:
    if not mastery:
        return "medium"
    m = mastery.lower()
    if "begin" in m or "low" in m or "strug" in m:
        return "easy"
    if "adv" in m or "expert" in m or "high" in m:
        return "hard"
    return "medium"

def choose_tool(message: str, chat_history: List[Dict]) -> str:
    msg = message.lower()
    if "note" in msg or "notes" in msg or "summar" in msg:
        return "note_maker"
    if "flash" in msg or "flashcard" in msg or "quiz" in msg:
        return "flashcard"
    if "explain" in msg or "concept" in msg or "what is" in msg:
        return "concept_explainer"
    # fallback heuristic: if has 'why' or 'how' -> concept_explainer
    if re.search(r"\bhow\b|\bwhy\b|\bwhat\b", msg):
        return "concept_explainer"
    return "note_maker"

def extract_topic(message: str, chat_history: List[Dict]) -> str:
    # very simple heuristic: first noun-ish phrase after 'on' or 'for'
    m = re.search(r"(?:on|for)\s+([A-Za-z0-9_\-\s]+)", message, re.I)
    if m:
        topic = m.group(1).strip().split(',')[0]
        return topic
    # fallback: take last 4 words as topic
    words = message.strip().split()
    return " ".join(words[-4:]) if len(words) >= 1 else message

def extract_parameters(user_info: UserInfo, chat_history: List[Dict], message: str) -> Dict[str, Any]:
    tool = choose_tool(message, chat_history)
    inferred = {}
    missing = []
    if tool == "note_maker":
        topic = extract_topic(message, chat_history)
        if not topic or topic.strip()=="":
            missing.append("topic")
        desired_depth = None
        # infer desired_depth from keywords
        if re.search(r"deep|detailed|in-depth|thorough", message, re.I):
            desired_depth = "deep"
        elif re.search(r"short|concise|quick|summary", message, re.I):
            desired_depth = "shallow"
        else:
            desired_depth = infer_difficulty_from_mastery(user_info.mastery_level_summary)
        inferred["desired_depth"] = desired_depth
        tool_input = {
            "topic": topic,
            "subject": None,
            "target_grade_level": user_info.grade_level,
            "desired_depth": desired_depth,
            "note_taking_style": user_info.learning_style_summary or "structured",
            "include_examples": bool(re.search(r"example|examples", message, re.I))
        }
        if missing:
            return {"tool_name": tool, "missing_params": missing, "inferred": inferred}
        return {"tool_name": tool, "tool_input": tool_input, "inferred": inferred}

    if tool == "flashcard":
        topic = extract_topic(message, chat_history)
        count_match = re.search(r"(\d+)[\s-]*(cards|flashcards|q)", message, re.I)
        count = int(count_match.group(1)) if count_match else 10
        difficulty = None
        if re.search(r"easy|beginner", message, re.I):
            difficulty = "easy"
        elif re.search(r"hard|advanced", message, re.I):
            difficulty = "hard"
        else:
            difficulty = infer_difficulty_from_mastery(user_info.mastery_level_summary)
        inferred["count"] = count
        inferred["difficulty"] = difficulty
        if not topic or topic.strip()=="":
            missing.append("topic")
        tool_input = {"topic": topic, "count": count, "difficulty": difficulty, "include_answers": True}
        if missing:
            return {"tool_name": tool, "missing_params": missing, "inferred": inferred}
        return {"tool_name": tool, "tool_input": tool_input, "inferred": inferred}

    if tool == "concept_explainer":
        concept = extract_topic(message, chat_history)
        audience = user_info.grade_level or "undergrad"
        focus = None
        inferred["audience_level"] = audience
        if not concept or concept.strip()=="":
            missing.append("concept")
        tool_input = {"concept": concept, "audience_level": audience, "focus_points": focus}
        if missing:
            return {"tool_name": tool, "missing_params": missing, "inferred": inferred}
        return {"tool_name": tool, "tool_input": tool_input, "inferred": inferred}

    # default fallback
    return {"tool_name": tool, "tool_input": {"topic": message}, "inferred": inferred}
