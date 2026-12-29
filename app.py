import gradio as gr
from dotenv import load_dotenv
import config
import ai_client
import service

load_dotenv()

def handle_submit(text, tone):
    return service.rewrite_bio(text, tone, ai_client.call_groq)

with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown("使用說明：貼上 50～800 字的自傳或申請動機，選擇語氣後按開始改寫。")
    input_text = gr.Textbox(label="貼上自傳或申請動機", lines=8, placeholder="請輸入 50～800 字的內容...")
    tone_dropdown = gr.Dropdown(choices=config.TONES, label="選擇語氣", value=config.TONES[0])
    submit_btn = gr.Button("開始改寫", variant="primary")
    status_out = gr.Textbox(label="狀態訊息", interactive=False)
    result_out = gr.Textbox(label="改寫結果", lines=8, interactive=False)
    suggestion_out = gr.Textbox(label="修改建議", lines=4, interactive=False)

    submit_btn.click(
        fn=handle_submit,
        inputs=[input_text, tone_dropdown],
        outputs=[status_out, result_out, suggestion_out]
    )

if __name__ == "__main__":
    demo.launch()