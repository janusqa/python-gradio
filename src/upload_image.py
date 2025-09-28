from pathlib import Path

import gradio as gr
from PIL import Image


def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    return image.resize(size=(width, height))


interface = gr.Interface(
    fn=resize_image,
    inputs=[
        gr.Image(type="pil", label="Upload an image to resize"),
        gr.Number(label="New width(px)"),
        gr.Number(label="New height(px)"),
    ],
    outputs=gr.Image(type="pil", label="Resized Image"),
)

if __name__ == "__main__":
    interface.launch()
