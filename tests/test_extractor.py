from app.extractor import extract_parameters
from app.models import UserInfo

def test_note_extraction():
    ui = UserInfo(user_id="u1", mastery_level_summary="beginner", grade_level="undergrad")
    res = extract_parameters(ui, [], "Make me concise notes on TCP headers")
    assert res["tool_name"] == "note_maker"
    assert "tool_input" in res
    assert res["tool_input"]["topic"].lower().startswith("tcp")

def test_flashcard_missing_topic():
    ui = UserInfo(user_id="u2", mastery_level_summary="intermediate")
    res = extract_parameters(ui, [], "Make 5 flashcards")
    # missing topic should be reported
    assert res.get("missing_params") is not None
