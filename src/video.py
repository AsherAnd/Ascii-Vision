import numpy as np
import cv2 as cv
import tkinter as tk
from typing import Union
from numpy.typing import NDArray
from PIL import Image, ImageTk


class VideoApp:
    def __init__(
        self,
        source: Union[int, str] = 0,
        screen_width: int = 1280,
        screen_height: int = 720,
    ):
        self.character_densities = [
            "Ñ@#W$9876543210?!abc;:+=-,._          ",
            "       .:-i|=+%O#@",
            "ሀለሐመሠረሰቀበተኀነአከወዐዘየደገጠጰጸፀፈፐ",
        ]

        self.screen_width = screen_width
        self.screen_height = screen_height

        # initialize video data
        self.source = 0
        self.cap = cv.VideoCapture(source)
        self.cap.set(cv.CAP_PROP_FRAME_WIDTH, self.screen_width)
        self.cap.set(cv.CAP_PROP_FRAME_HEIGHT, self.screen_height)
        if not self.cap.isOpened():
            print("Cannot open camera")
            exit()

        # initialize GUI
        self.window = tk.Tk()
        self.window.geometry(f"{self.screen_width}x{self.screen_height}")
        self.window.title("Ascii Vision")
        self.window.bind("WM_DELETE_WINDOW", self.quit)

        self.label_widgets = tk.Label(self.window)
        self.label_widgets.pack()

        self.button = tk.Button(
            self.window, text="Open Camera", command=self.open_camera
        )
        self.button.pack()

    def map_characters(self, point, max, character_length) -> int:
        return int(point / max * character_length - 1)

    def ascii_convert(
        self,
        frame: NDArray[np.uint8],
        characters: str = "        .:░▒▓█",
        inverse: bool = True,
        char_width: int = 8,
        char_height: int = 12,
        font_size: float = 0.4,
        font: int = cv.FONT_HERSHEY_SIMPLEX,
    ) -> NDArray[np.uint8]:
        frame_height, frame_width = frame.shape[:2]
        inverse_value = 1 if inverse else -1
        new_frame = np.zeros((frame_height, frame_width), np.uint8)

        # convert to gray scale
        frame = cv.resize(
            frame,
            (frame_width // char_width, frame_height // char_height),
            interpolation=cv.INTER_NEAREST,
        )
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

        for col in range(frame.shape[0]):
            for row in range(frame.shape[1]):
                # map the char index values to brightness values
                char_index = self.map_characters(frame[col, row], 255, len(characters))
                ascii_char = characters[char_index * inverse_value]

                # show ascii values
                cv.putText(
                    new_frame,
                    ascii_char,
                    org=(row * char_width + 12, col * char_height + 5),
                    fontFace=font,
                    fontScale=font_size,
                    color=(255, 255, 255),
                    thickness=1,
                )

        return new_frame

    def open_camera(self) -> None:
        # Capture frame-by-frame
        ret, frame = self.cap.read()

        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            self.quit()

        # flip camera footage
        if isinstance(self.source, int):
            frame = cv.flip(frame, 1)

        # convert to frame
        ascii_image = self.ascii_convert(
            frame=frame, characters=self.character_densities[0]
        )
        pillow_image = Image.fromarray(ascii_image)
        photo_image = ImageTk.PhotoImage(image=pillow_image)

        # update label
        self.label_widgets.photo_image = photo_image
        self.label_widgets.configure(image=photo_image)

        # update frame
        self.label_widgets.after(5, self.open_camera)

    def run(self) -> None:
        self.window.mainloop()

    def quit(self) -> None:
        self.window.quit()
        self.cap.release()
        cv.destroyAllWindows()
