import os
import sys
import cv2
import pyscreenshot as ImageGrab
import pyzxing

sys.path.append("app/menu")
from menu_json_manager import add_json


class PNGManagements:
    def save_file(self, content_file, file_name):
        with open(file_name, "a") as file:
            file.write(content_file)

    def remove_file_into_temp(self, path_file_tmp):
        try:
            os.remove(path_file_tmp)
        except FileNotFoundError:
            print("Arquivo não encontrado")
        except PermissionError:
            print("Permissão negada, não foi possível excluir arquivo")
        except Exception as e:
            print(f"Ocorreu erro ao excluir arquivo: {e}")

    def read_qrcode_png(self, path_file):
        # self.screen_capture(path_file)

        img = cv2.imread(path_file, cv2.IMREAD_GRAYSCALE)

        reader = pyzxing.BarCodeReader()

        decoded_info = reader.decode_array(img)

        if decoded_info:
            decoded = str(decoded_info[0]["parsed"])
            code = decoded.split("=", 2)
            result_decoded = code[1].replace("'", "")

            return result_decoded

        else:
            return None

    def screen_capture(self, path_file):
        image = ImageGrab.grab(bbox=(0, 0, 1920, 1080))
        image.save(path_file, "bmp")

    def add_secrets_json(self, content_file, file_name):
        add_json(file_name, content_file)

    def full_screen_capture(self, path_file):
        image = ImageGrab.grab()
        image.save(path_file, "bmp")
