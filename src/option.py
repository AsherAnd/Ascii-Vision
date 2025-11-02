import tkinter as tk


class OptionsMenu(tk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
        open_camera_command,
        select_file_command,
        close_command,
        is_recording: tk.BooleanVar,
        record_command,
    ):
        super().__init__(parent)

        self.open_camera_command = open_camera_command
        self.select_file_command = select_file_command
        self.close_command = close_command
        self.is_recording = is_recording
        self.record_command = record_command

        self._create_widgets()
        self._setup_layout()

        self.is_recording.trace_add("write", lambda *args: self.update_record_button())

    def _create_widgets(self) -> None:
        """Creates the two source selection buttons."""

        self.camera_button = tk.Button(
            self,
            text="Open Camera",
            command=self.open_camera_command,
        )

        self.file_button = tk.Button(
            self,
            text="Select Video File",
            command=self.select_file_command,
        )

        self.close_button = tk.Button(
            self,
            text="Close Video",
            command=self.close_command,
            bg="red",
            fg="white",
        )

        self.record_button = tk.Button(
            self,
            text="Start Recording",
            command=self.record_command,
            bg="green",
            fg="white",
        )

    def _setup_layout(self) -> None:
        # Make the column expand to ensure buttons fill the space
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        tk.Label(self, text="Select Source", font=("Inter", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 10), sticky="ew"
        )

        # Button layout
        self.camera_button.grid(row=1, column=0, padx=5, sticky="ew")
        self.file_button.grid(row=1, column=1, padx=5, sticky="ew")

    def toggle_button_options(self, show: bool) -> None:
        # Toggles the visibility between the source buttons and the close/recording button
        if show:
            self.camera_button.grid_forget()
            self.file_button.grid_forget()
            self.close_button.grid(row=1, column=0, padx=5, sticky="ew")
            self.record_button.grid(row=1, column=1, padx=5, sticky="ew")
        else:
            self.close_button.grid_forget()
            self.record_button.grid_forget()
            self.camera_button.grid(row=1, column=0, padx=5, sticky="ew")
            self.file_button.grid(row=1, column=1, padx=5, sticky="ew")

    def update_record_button(self) -> None:
        if self.is_recording.get():
            self.record_button.config(text="Stop Recording", bg="red")
        else:
            self.record_button.config(text="Start Recording", bg="green")
