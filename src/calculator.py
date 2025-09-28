import gradio as gr


def calculate(operand_1: int, operand_2: int, operator: str) -> float:
    result: float = 0

    match operator:
        case "+":
            result = operand_1 + operand_2
        case "-":
            result = operand_1 - operand_2
        case "x":
            result = operand_1 * operand_2
        case "/":
            if operand_2 > 0:
                result = operand_1 / operand_2
            else:
                raise RuntimeError("Division by 0")
        case _:
            raise RuntimeError("Inalid Operation")

    return result


interface = gr.Interface(
    fn=calculate,
    inputs=[
        gr.Number(label="First Number"),
        gr.Number(label="Second Number"),
        gr.Dropdown(label="Select Operation", choices=["+", "-", "x", "/"]),
    ],
    outputs=gr.Number(label="Result", interactive=False),
)

if __name__ == "__main__":
    interface.launch()
