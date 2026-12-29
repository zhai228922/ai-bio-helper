import config
import service


def fake_ai(text: str, tone: str) -> str:
    return (
        "改寫：這是一段簡潔版的測試自我介紹。\n"
        "建議：語氣更自然\n"
        "建議：結構更精簡"
    )


def test_m1_tones_count():
    assert len(config.TONES) == 6


def test_m1_fake_ai():
    bio = "這是一段長度超過二十個字的測試自我介紹內容，用來確認假 AI 函式有被正常呼叫與解析。"* 3
    msg, rewritten, suggestions = service.rewrite_bio(bio, "簡潔", fake_ai)
    assert "簡潔版" in rewritten