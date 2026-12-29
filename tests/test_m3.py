import service




def fake_ai(text, tone):
    return "這個回覆沒有指定格式"




def test_wrong_format():
    msg, rewritten, suggestions = service.rewrite_bio("我" * 60, "謙虛", fake_ai)
    assert msg == "AI 回覆格式不正確，請再試一次。"
    assert rewritten == ""
