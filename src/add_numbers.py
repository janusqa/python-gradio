import gradio as gr


def add_number(a: int, b: int) -> int:
    return a + b


interface = gr.Interface(
    fn=add_number,
    inputs=[gr.Number(label="First Number"), gr.Number(label="Second Number")],
    outputs=gr.Number(label="Sum"),
)

if __name__ == "__main__":
    interface.launch()
