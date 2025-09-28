import gradio as gr


def square_number(num: int) -> int:
    return num**2


interface = gr.Interface(
    fn=square_number,
    inputs=[gr.Slider(minimum=0, maximum=100, step=1, label="Select a number")],
    outputs=gr.Number(label="Number Squared", interactive=False),
)


if __name__ == "__main__":
    interface.launch()
