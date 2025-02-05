import os
import sys
import time
from PIL import Image, ImageTk
from tkinter import Tk, Label


sys.path.append("app/commons")

from png_managements import PNGManagements


def generate_evidence(input_folder):
    input_folder_flip = input_folder.split("screenshots/", 2)
    output_folder = f"evidences/{input_folder_flip[1]}"

    os.makedirs(output_folder, exist_ok=True)
    image_files = [
        f
        for f in os.listdir(input_folder)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]

    for image_file in image_files:
        input_path = os.path.join(input_folder, image_file)
        output_path = os.path.join(output_folder, image_file)

        img = Image.open(input_path)

        screen_tk = Tk()
        screen_tk.title(image_file)
        screen_tk.geometry(f"{img.width}x{img.height}+{0}+{0}")

        tk_img = ImageTk.PhotoImage(img)

        label = Label(screen_tk, image=tk_img)
        label.pack()

        time.sleep(1)

        screen_tk.update()
        png_manager = PNGManagements()

        png_manager.screen_capture(output_path)

        screen_tk.destroy()


def start_evidences():
    input_folder = input(
        "Digite o caminho relativo da pasta de origem das evidências: "
    )
    generate_evidence(input_folder)
    print("Evidencias renderizadas com sucesso!")


if __name__ == "__main__":
    start_evidences()
