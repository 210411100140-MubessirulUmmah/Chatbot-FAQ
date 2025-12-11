import gradio as gr

# Daftar FAQ (kunci: pertanyaan, nilai: jawaban)
FAQ = {
    "jam kerja": "Jam operasional kami adalah 09.00–17.00 WIB.",
    "lokasi kantor": "Kantor kami berada di Menara Prima, Mega Kuningan, Jakarta Selatan.",
    "ai automation": "AI Automation mencakup pembuatan chatbot, workflow automation, dan integrasi AI.",
    "program magang": "Program magang berlangsung selama 3 bulan dengan sistem full WFO."
}

def answer_question(message, history):
    message_lower = message.lower()

    # Cari jawaban yang cocok
    for key in FAQ:
        if key in message_lower:
            reply = FAQ[key]
            break
    else:
        reply = "Maaf, saya belum memiliki jawaban untuk pertanyaan tersebut."

    # Format history sesuai format baru Gradio
    history = history or []
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})

    return history, history


with gr.Blocks(title="Valord AI Chatbot") as demo:
    gr.Markdown("# 🤖 Valord AI Chatbot\nChatbot demo untuk portofolio AI Automation.")

    chatbot = gr.Chatbot(height=350)
    msg = gr.Textbox(label="Ketik pesan…")
    clear = gr.Button("Hapus Chat")

    msg.submit(answer_question, [msg, chatbot], [chatbot, chatbot])
    clear.click(lambda: [], None, chatbot)

demo.launch()
