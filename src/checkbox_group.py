import gradio as gr


def favorite_colors(choices: list[str]) -> str:
    return ", ".join(choices) if len(choices) > 0 else "No colors were selected."


interface = gr.Interface(
    fn=favorite_colors,
    inputs=[
        gr.CheckboxGroup(
            label="Select your favorite colors",
            choices=["Red", "Blue", "Green", "Yellow", "Black", "White"],
        )
    ],
    outputs=gr.Text(label="You selected:"),
)

if __name__ == "__main__":
    interface.launch()
