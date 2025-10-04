from app.tools import note_maker, flashcard_maker, concept_explainer
from typing import Dict, Any

def dispatch_tool(tool_name: str, tool_input: Dict[str, Any], user_info) -> Dict[str, Any]:
    # In a real system we'd call the real tool clients here (APIs, LLMs, etc.).
    # This dispatcher validates the existence of the tool and calls the mock.
    if tool_name == "note_maker":
        return note_maker(tool_input)
    if tool_name == "flashcard":
        return flashcard_maker(tool_input)
    if tool_name == "concept_explainer":
        return concept_explainer(tool_input)
    raise ValueError(f"Unknown tool: {tool_name}")
