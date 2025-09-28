import gradio as gr


def reverse_text(s: str) -> str:
    return s[::-1]


interface = gr.Interface(
    fn=reverse_text,
    inputs=[gr.Text(label="Enter Text")],
    outputs=gr.Text(label="Reversed Text", interactive=False),
)

if __name__ == "__main__":
    interface.launch()
