import config

def count_chars(text: str) -> int:
    """計算字數，不算空白和換行"""
    return len("".join(text.split()))

def parse_reply(reply: str):
    """解析 AI 回覆，回傳 (改寫全文, 建議清單)"""
    if "改寫：" not in reply:
        return None, []
    
    lines = reply.splitlines()
    rewritten_lines = []
    suggestions = []
    in_rewritten = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("建議："):
            in_rewritten = False
            suggestions.append(stripped.replace("建議：", "", 1).strip())
        elif "改寫：" in line and not in_rewritten:
            in_rewritten = True
            rewritten_lines.append(line.split("改寫：", 1)[1].strip())
        elif in_rewritten:
            rewritten_lines.append(line)

    rewritten_text = "\n".join(rewritten_lines).strip()
    return rewritten_text, suggestions[:config.SUGGESTION_COUNT]

def rewrite_bio(text: str, tone: str, ai_func) -> tuple[str, str, str]:
    """
    回傳：(狀態訊息, 改寫結果, 建議文字)
    """
    if not text or not text.strip():
        return "請先貼上自傳內容。", "", ""
    
    if tone not in config.TONES:
        return "請選擇語氣。", "", ""

    orig_len = count_chars(text)
    if orig_len < config.MIN_LENGTH:
        return f"內容太短，請至少寫 {config.MIN_LENGTH} 字。", "", ""
    if orig_len > config.MAX_LENGTH:
        return f"內容太長，請在 {config.MAX_LENGTH} 字以內。", "", ""

    try:
        reply = ai_func(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", ""

    rewritten, suggestions = parse_reply(reply)
    if rewritten is None:
        return "AI 回覆格式不正確，請再試一次。", "", ""

    new_len = count_chars(rewritten)
    msg = f"改寫完成，共 {new_len} 字。"
    if new_len > orig_len * 1.5:
        msg += "改寫後比原文長很多，請確認內容。"
    msg += "送出前請再自己讀一遍。"
    suggestions_text = "\n".join(f"{i+1}. {s}" for i, s in enumerate(suggestions))
    return msg, rewritten, suggestions_text