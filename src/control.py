import tkinter as tk


class ControlPanel(tk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
    ):
        super().__init__(parent)
        self.app = parent

        self.is_ascii = self.app.is_ascii
        self.is_inverse = self.app.is_inverse
        self.is_mirror = self.app.is_mirror
        self.threshold = self.app.threshold
        self.char_width = self.app.char_width
        self.char_height = self.app.char_height
        self.font_size = self.app.font_size
        self.selected_density = self.app.selected_character_density
        self.toggle_command = self.app.toggle_button

        self._create_widgets()
        self._setup_layout()

    def _create_widgets(self) -> None:
        """Initializes all control widgets."""
        self.title_label = tk.Label(
            self, text="ASCII Controls", font=("Inter", 12, "bold")
        )

        # Ascii Effect
        self.ascii_check = tk.Checkbutton(
            self,
            text="Ascii Effect",
            variable=self.is_ascii,
            command=lambda: self.toggle_command(self.is_ascii),
        )

        # Inverse Checkbox
        self.inverse_check = tk.Checkbutton(
            self,
            text="Invert Ascii",
            variable=self.is_inverse,
            command=lambda: self.toggle_command(self.is_inverse),
        )

        # Mirror Checkbox
        self.mirror_check = tk.Checkbutton(
            self,
            text="Mirror Video Feed",
            variable=self.is_mirror,
            command=lambda: self.toggle_command(self.is_mirror),
        )

        # Threshold Slider
        self.threshold_label = tk.Label(self, text="Grayscale Threshold (0-255)")
        self.threshold_slider = tk.Scale(
            self,
            variable=self.threshold,
            from_=0,
            to=255,
            orient=tk.HORIZONTAL,
            length=250,
            command=lambda val: self.toggle_command(self.threshold),
            relief=tk.FLAT,
        )

        # Font Size Slider
        self.font_size_label = tk.Label(self, text="Font Size (10-48)")
        self.font_size_slider = tk.Scale(
            self,
            variable=self.font_size,
            from_=10,
            to=48,
            resolution=2,
            orient=tk.HORIZONTAL,
            length=250,
            command=lambda val: self.toggle_command(self.font_size),
            relief=tk.FLAT,
        )

        # Character Width Slider
        self.char_width_label = tk.Label(self, text="Char Width (4-16 px)")
        self.char_width_slider = tk.Scale(
            self,
            variable=self.char_width,
            from_=4,
            to=16,
            orient=tk.HORIZONTAL,
            length=250,
            command=lambda val: self.toggle_command(self.char_width),
            relief=tk.FLAT,
        )

        # Character Height Slider
        self.char_height_label = tk.Label(self, text="Char Height (6-24 px)")
        self.char_height_slider = tk.Scale(
            self,
            variable=self.char_height,
            from_=6,
            to=24,
            orient=tk.HORIZONTAL,
            length=250,
            command=lambda val: self.toggle_command(self.char_height),
            relief=tk.FLAT,
        )

        # Character Density Dropdown
        self.density_label = tk.Label(self, text="Character Map:")
        self.character_dropdown: tk.OptionMenu = tk.OptionMenu(
            self,
            self.selected_density,
            *self.app.character_densities,
        )
        self.character_dropdown.config(
            relief=tk.RIDGE, bg="white", activebackground="lightgray"
        )

    def _setup_layout(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        row = 0
        self.title_label.grid(row=row, column=0, pady=(0, 10), sticky="ew")
        row += 1

        # Checkboxes
        self.ascii_check.grid(row=row, column=0, pady=5, sticky="w")
        row += 1
        self.inverse_check.grid(row=row, column=0, pady=5, sticky="w")
        row += 1
        self.mirror_check.grid(row=row, column=0, pady=5, sticky="w")
        row += 1

        # Sliders
        self.threshold_label.grid(row=row, column=0, sticky="w")
        row += 1
        self.threshold_slider.grid(row=row, column=0, sticky="ew")
        row += 1

        self.font_size_label.grid(row=row, column=0, sticky="w")
        row += 1
        self.font_size_slider.grid(row=row, column=0, sticky="ew")
        row += 1

        self.char_width_label.grid(row=row, column=0, sticky="w")
        row += 1
        self.char_width_slider.grid(row=row, column=0, sticky="ew")
        row += 1

        self.char_height_label.grid(row=row, column=0, sticky="w")
        row += 1
        self.char_height_slider.grid(row=row, column=0, sticky="ew")
        row += 1

        # Drop down
        self.density_label.grid(row=row, column=0, pady=(10, 0), sticky="w")
        row += 1
        self.character_dropdown.grid(row=row, column=0, pady=(0, 10), sticky="ew")
        row += 1
