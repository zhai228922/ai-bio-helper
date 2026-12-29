import config
import service


def fake_ai(text: str, tone: str) -> str:
    """假的 AI 回傳，不呼叫外部 API"""
    return (
        "改寫：這是一段測試用的自傳內容。\n"
        "建議：語氣很自然\n"
        "建議：結構清楚"
    )


def test_tone_includes_enthusiastic():
    """確認任務 4 的『熱情』語氣有在 config.TONES 裡"""
    assert "熱情" in config.TONES


def test_success_message_includes_reminder():
    """確認任務 3 的成功訊息結尾有加上提醒文字"""
    msg, rewritten, suggestions = service.rewrite_bio(
        "這是一段超過五十字的原始自傳測試文字，用來確保字數檢查會順利通過，並且成功呼叫假的 AI 函式進行改寫與解析。",
        "熱情",
        fake_ai,
    )
    assert "送出前請再自己讀一遍。" in msg