from pathlib import Path
from typing import BinaryIO

import gradio as gr


def word_count(file: str | BinaryIO) -> str:
    file_path = file if isinstance(file, str) else file.name

    with Path(file_path).open("r", encoding="utf-8") as f:
        content = f.read()
        return f"The file contains {len(content.split())} words."

    return 0


interface = gr.Interface(
    fn=word_count,
    inputs=[gr.File(label="Upload a text file")],
    outputs=gr.Text(label="Word Count"),
)

if __name__ == "__main__":
    interface.launch()
