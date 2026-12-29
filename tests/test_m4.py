import config
import service


def fake_ai(text: str, tone: str) -> str:
    return (
        "改寫：這是一段自信版的測試自我介紹。\n"
        "建議：強調成果\n"
        "建議：語氣更肯定"
    )


def test_m4_has_confident():
    assert "自信" in config.TONES


def test_m4_fake_ai():
    bio = "這是一段用來測試的自我介紹內容，確認字數足夠通過最小長度限制並順利呼叫假 AI 函式。" * 3
    msg, rewritten, suggestions = service.rewrite_bio(bio, "自信", fake_ai)
    assert "自信版" in rewritten