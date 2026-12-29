# AI 自傳修飾小幫手
期末上機考｜題目三
## 系統架構

- `config.py`：設定層（語氣清單、字數上下限、建議條數、模型名稱）
- `ai_client.py`：AI 呼叫層（讀取 API key、組出給 AI 的指令、呼叫 Groq、提供假 AI）
- `service.py`：應用邏輯層（輸入檢查、狀態訊息、字數計算、解析 AI 回覆）
- `app.py`：介面層（Gradio 網頁畫面）