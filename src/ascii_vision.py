import tkinter as tk
from tkinter import filedialog
import control
import option
import video


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Ascii Vision")
        self.screen_width = int(self.winfo_screenwidth() * 0.7)
        self.screen_height = int(self.winfo_screenheight() * 0.7)
        self.geometry(f"{self.screen_width}x{self.screen_height}")

        # Configure grid
        # Columns: [Video/Buttons (main space) | Video/Buttons (main space) | Controls (skinny)]
        self.grid_columnconfigure(0, weight=4)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=0, minsize=300)

        # Rows: [Video/Controls (main space) | Options Menu (bottom, fixed height)]
        self.grid_rowconfigure(0, weight=1)  # Video and Controls row
        self.grid_rowconfigure(
            1, weight=0, minsize=50
        )  # Options menu row (doesn't stretch)

        # State configurations
        self.character_densities = [
            "Ñ@#W$9876543210?!abc;:+=-,._          ",
            "       .:-i|=+%O#@",
            "ሀለሐመሠረሰቀበተኀነአከወዐዘየደገጠጰጸፀፈፐ",
            "        .:░▒▓█",
        ]
        self.is_ascii = tk.BooleanVar(value=True)
        self.is_inverse = tk.BooleanVar(value=False)
        self.is_mirror = tk.BooleanVar(value=True)
        self.is_recording = tk.BooleanVar(value=False)

        # Initialize the video frame (middle section)
        self.video_frame = video.VideoFrame(
            self,
            is_ascii=self.is_ascii,
            is_inverse=self.is_inverse,
            is_mirror=self.is_mirror,
            is_recording=self.is_recording,
        )

        # Initialize options buttons (bottom section)
        self.options_menu = option.OptionsMenu(
            self,
            open_camera_command=self.open_camera,
            select_file_command=self.select_file,
            close_command=self.close_video,
            is_recording=self.is_recording,
            record_command=self.toggle_recording,
        )

        # Initialize control menu (top-right corner)
        self.control_panel = control.ControlPanel(
            self, self.is_ascii, self.is_inverse, self.is_mirror, self.toggle_button
        )

        self._setup_layout()

        self.bind("WM_DELETE_WINDOW", self.quit)

    def _setup_layout(self) -> None:

        self.video_frame.canvas.grid(
            row=0, column=0, columnspan=2, padx=10, pady=10, sticky="nsew"
        )

        self.control_panel.grid(row=0, column=2, padx=10, pady=10, sticky="nw")

        self.options_menu.grid(
            row=1, column=0, columnspan=2, pady=10, padx=10, sticky="ew"
        )

    def toggle_button(self, toggled_button: tk.BooleanVar) -> None:
        print(f"MainApp received: '{toggled_button}' changed to {toggled_button.get()}")

    def toggle_recording(self) -> None:
        if (
            self.video_frame.getCapture() is None
            or not self.video_frame.getCapture().isOpened()
        ):
            print("Cannot start/stop recording: No video source is open.")
            return

        if self.is_recording.get():
            self.video_frame.stop_recording()
        else:
            self.video_frame.start_recording()

    def open_camera(self) -> None:
        self.video_frame.set_video_source(0)
        self.video_frame.update()
        self.options_menu.toggle_button_options(True)

    def select_file(self) -> None:
        # Define file types to filter in the dialog
        filetypes = (
            ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv"),
            ("All files", "*.*"),
        )

        file_path = filedialog.askopenfilename(
            title="Select a Video File",
            initialdir="/",
            filetypes=filetypes,
        )

        if file_path:
            self.video_frame.set_video_source(file_path)

            if (
                self.video_frame.getCapture()
                and self.video_frame.getCapture().isOpened()
            ):
                self.video_frame.update()
                self.options_menu.toggle_button_options(True)
            else:
                self.options_menu.toggle_button_options(False)

    def close_video(self):
        self.video_frame.close()
        self.options_menu.toggle_button_options(False)

    def quit(self) -> None:
        self.video_frame.close()
        self.destroy()
