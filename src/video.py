import numpy as np
import cv2 as cv
import tkinter as tk
from numpy.typing import NDArray
from PIL import Image, ImageTk, ImageDraw, ImageFont
import os


class VideoFrame(tk.Frame):
    def __init__(self, parent: tk.Widget):
        super().__init__(parent)
        self.canvas = tk.Label(parent, bg="gray")

        self.app_controller = parent

        self.source = None
        self.cap = None
        self.video_writer = None
        self.output_filename = "ascii_vision_output.avi"
        self._latest_frame = None

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.font_name = "NotoSansEthiopic-VariableFont_wdth,wght.ttf"
        self._font_path = os.path.join(base_dir, "fonts", self.font_name)

        self._current_font_size = self.font_size
        self.font_face = ImageFont.load_default()
        self.load_font_at_size(self._current_font_size)

    # Helper properties to access controller state cleanly
    @property
    def is_ascii(self):
        return self.app_controller.is_ascii.get()

    @property
    def is_inverse(self):
        return self.app_controller.is_inverse.get()

    @property
    def is_mirror(self):
        return self.app_controller.is_mirror.get()

    @property
    def is_recording(self):
        return self.app_controller.is_recording

    @property
    def threshold_val(self):
        return int(self.app_controller.threshold.get())

    @property
    def char_width(self):
        return int(self.app_controller.char_width.get())

    @property
    def char_height(self):
        return int(self.app_controller.char_height.get())

    @property
    def font_size(self):
        return self.app_controller.font_size.get()

    @property
    def selected_density(self):
        return self.app_controller.selected_character_density.get()

    def load_font_at_size(self, size: int) -> None:
        # Only attempt to load if a valid path was set
        if self._font_path and os.path.exists(self._font_path):
            try:
                self.font_face = ImageFont.truetype(self._font_path, size=size)
                self._current_font_size = size
            except IOError:
                print(
                    f"Error: Could not load {self.font_name} from {self._font_path}. Using default system font."
                )
                self.font_face = ImageFont.load_default()
        else:
            print(
                f"Error: {self.font_name} file not found at expected path: {self._font_path}. Using default system font."
            )
            self.font_face = ImageFont.load_default()

    def getCapture(self) -> cv.VideoCapture:
        return self.cap

    def set_video_source(self, source) -> None:
        # Remove label background
        self.canvas.config(bg=self.canvas.master.cget("bg"))

        # if source is open video
        self.source = source
        self.cap = cv.VideoCapture(source)
        if not self.cap.isOpened():
            print("Cannot open camera")
            exit()

    def map_characters(self, point, max, character_length) -> int:
        return int(point / max * character_length - 1)

    def ascii_convert(
        self,
        frame: NDArray[np.uint8],
        characters: str = "Ñ@#W$9876543210?!abc;:+=-,._          ",
        inverse: bool = False,
        char_width: int = 8,
        char_height: int = 12,
        font_size: float = 10,
        threshold: int = 128,
    ) -> NDArray[np.uint8]:

        frame_height, frame_width = frame.shape[:2]
        inverse_value = 1 if inverse else -1
        new_frame = np.zeros((frame_height, frame_width), np.uint8)

        # Convert to gray scale
        frame = cv.resize(
            frame,
            (frame_width // char_width, frame_height // char_height),
            interpolation=cv.INTER_NEAREST,
        )
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

        _, frame = cv.threshold(frame, threshold, None, cv.THRESH_TOZERO_INV)

        # Create a blank white image (255) for the ASCII output
        new_frame = Image.new("L", (frame_width, frame_height), color=0)
        draw = ImageDraw.Draw(new_frame)

        if font_size != self._current_font_size:
            self.load_font_at_size(font_size)

        for col in range(frame.shape[0]):
            for row in range(frame.shape[1]):
                # Map the char index values to brightness values
                char_index = self.map_characters(frame[col, row], 255, len(characters))
                ascii_char = characters[char_index * inverse_value]

                x = row * char_width
                y = col * char_height

                draw.text((x, y), ascii_char, fill=255, font=self.font_face)

        return new_frame

    def open_camera(self) -> None:
        # Capture frame-by-frame
        ret, frame = self.getCapture().read()

        if not ret:
            print("Can't receive frame (stream end?). Closing ...")

            if self.is_recording:
                self.stop_recording()

            self.canvas.configure(image=[])
            self.close()
            return

        # Maintain aspect ratio
        label_w = self.canvas.winfo_width()
        label_h = self.canvas.winfo_height()

        # Only resize if size changed
        if hasattr(self, "_last_size"):
            if self._last_size == (label_w, label_h):
                pass
            else:
                self._last_size = (label_w, label_h)
        else:
            self._last_size = (label_w, label_h)

        if label_w > 0 and label_h > 0:
            frame = self._resize_with_aspect_ratio(frame, (label_w, label_h))

        # Flip camera footage
        if isinstance(self.source, int) and self.is_mirror:
            frame = cv.flip(frame, 1)

        # Change to ascii
        if self.is_ascii:
            frame = self.ascii_convert(
                frame=frame,
                characters=self.selected_density,
                inverse=self.is_inverse,
                char_width=self.char_width,
                char_height=self.char_height,
                font_size=self.font_size,
                threshold=self.threshold_val,
            )
        else:
            frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
            frame = Image.fromarray(frame)

        photo_image = ImageTk.PhotoImage(image=frame)

        # --- Recording Logic ---
        if self.is_recording and self.video_writer is not None:
            self.video_writer.write(frame)

        # Update label
        self.canvas.photo_image = photo_image
        self.canvas.configure(image=photo_image)
        self.update()

    def stop_recording(self):
        if self.video_writer:
            self.video_writer.release()
            self.video_writer = None
            print(f"Recording stopped and file saved: {self.output_filename}")

        self.is_recording.set(False)

    def update(self) -> None:
        self.canvas.after(15, self.open_camera)

    def close(self) -> None:
        self.getCapture().release()
        cv.destroyAllWindows()

    def _resize_with_aspect_ratio(self, frame, target_size) -> cv.resize:
        target_w, target_h = target_size
        h, w, _ = frame.shape

        aspect_frame = w / h
        aspect_target = target_w / target_h

        if aspect_frame > aspect_target:
            new_w = target_w
            new_h = int(target_w / aspect_frame)
        else:
            new_h = target_h
            new_w = int(target_h * aspect_frame)

        resized = cv.resize(frame, (new_w, new_h))

        return resized
