from social_bridge.nlp.pipeline import analyze_user_message
from social_bridge.safety.safety_layer import check_safety


def test_loneliness_message_pipeline():
    analysis = analyze_user_message("I feel lonely and no one texts me anymore.")
    assert analysis["emotion"].label == "loneliness"
    assert analysis["intent"].label == "venting"


def test_crisis_safety_override():
    safety = check_safety("I might harm myself tonight.")
    assert safety.safe is False
    assert safety.risk_level == "high"
    assert safety.response_override is not None
