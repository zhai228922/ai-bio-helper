import os
from groq import Groq
import config

def build_prompt(text: str, tone: str) -> str:
    return (
        f"請以「{tone}」的語氣改寫以下自傳或申請動機，使其更通順。\n"
        f"不要捏造經歷。\n"
        f"回覆格式必須嚴格遵守：\n"
        f"先寫「改寫：」再接改寫後的全文（可以分段）。\n"
        f"全文寫完後，每一行以「建議：」開頭寫一條修改建議，共 {config.SUGGESTION_COUNT} 條。\n\n"
        f"原文：\n{text}"
    )

def call_groq(text: str, tone: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("缺少 GROQ_API_KEY")
    client = Groq(api_key=api_key)
    prompt = build_prompt(text, tone)
    response = client.chat.completions.create(
        model=config.MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content

def fake_ai(text: str, tone: str) -> str:
    """測試用的假 AI，不呼叫外部 API"""
    return (
        f"改寫：這是一段使用「{tone}」語氣改寫的示範自傳內容，表達清晰且通順。\n"
        f"建議：可以多加一些具體的數據或成果。\n"
        f"建議：結尾可以更明確點出未來展望。\n"
        f"建議：語句可以再精簡一些。"
    )