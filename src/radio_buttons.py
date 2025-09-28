import gradio as gr


def quizz(choice: str) -> str:
    return "Correct" if choice == "Python" else "Incorrect"


interface = gr.Interface(
    fn=quizz,
    inputs=[
        gr.Radio(
            label="Which programming language is known as the snake",
            choices=["Java", "C++", "Python", "JavaScript"],
        ),
    ],
    outputs=gr.Text(label="Result"),
)

if __name__ == "__main__":
    interface.launch()
