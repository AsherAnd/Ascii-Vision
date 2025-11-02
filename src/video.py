import numpy as np
import cv2 as cv
import tkinter as tk
from numpy.typing import NDArray
from PIL import Image, ImageTk


class VideoFrame(tk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
        is_ascii: tk.BooleanVar,
        is_inverse: tk.BooleanVar,
        is_mirror: tk.BooleanVar,
        is_recording: tk.BooleanVar,
    ):
        super().__init__(parent)
        self.canvas = tk.Label(parent, bg="gray")

        self.is_ascii = is_ascii
        self.is_inverse = is_inverse
        self.is_mirror = is_mirror
        self.is_recording = is_recording

        self.source = None
        self.cap = None
        self.video_writer = None
        self.output_filename = "ascii_vision_output.avi"
        self._latest_frame = None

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
        font_size: float = 0.4,
        font: int = cv.FONT_HERSHEY_SIMPLEX,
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

        for col in range(frame.shape[0]):
            for row in range(frame.shape[1]):
                # Map the char index values to brightness values
                char_index = self.map_characters(frame[col, row], 255, len(characters))
                ascii_char = characters[char_index * inverse_value]

                # Show ascii values
                cv.putText(
                    new_frame,
                    ascii_char,
                    org=(row * char_width + 5, col * char_height + 12),
                    fontFace=font,
                    fontScale=font_size,
                    color=(255, 255, 255),
                    thickness=1,
                )

        return new_frame

    def open_camera(self) -> None:
        # Capture frame-by-frame
        ret, frame = self.getCapture().read()

        if not ret:
            print("Can't receive frame (stream end?). Closing ...")

            if self.is_recording.get():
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
        if isinstance(self.source, int) and self.is_mirror.get():
            frame = cv.flip(frame, 1)

        # Change to ascii
        if self.is_ascii.get():
            frame = self.ascii_convert(frame=frame, inverse=self.is_inverse.get())
        else:
            frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

        pillow_image = Image.fromarray(frame)
        photo_image = ImageTk.PhotoImage(image=pillow_image)

        # --- Recording Logic ---
        if self.is_recording.get() and self.video_writer is not None:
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
        self.canvas.after(30, self.open_camera)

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
