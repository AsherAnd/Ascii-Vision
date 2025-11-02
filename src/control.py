import tkinter as tk


class ControlPanel(tk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
        is_ascii: tk.BooleanVar,
        is_inverse: tk.BooleanVar,
        is_mirror: tk.BooleanVar,
        toggle_command,
    ):
        super().__init__(parent)

        self.is_ascii = is_ascii
        self.is_inverse = is_inverse
        self.is_mirror = is_mirror
        self.toggle_command = toggle_command

        self._create_widgets()
        self._setup_layout()

    def _create_widgets(self) -> None:
        """Initializes all control widgets."""
        self.title_label = tk.Label(
            self, text="ASCII Controls", font=("Inter", 12, "bold")
        )

        self.ascii_check = tk.Checkbutton(
            self,
            text="Ascii Effect",
            variable=self.is_ascii,
            command=lambda: self.toggle_command(self.is_ascii),
        )

        # 2. Inverse Checkbox (toggles immediately)
        self.inverse_check = tk.Checkbutton(
            self,
            text="Inverse Brightness",
            variable=self.is_inverse,
            command=lambda: self.toggle_command(self.is_inverse),
        )

        # 3. Mirror Checkbox (toggles immediately)
        self.mirror_check = tk.Checkbutton(
            self,
            text="Mirror Video Feed",
            variable=self.is_mirror,
            command=lambda: self.toggle_command(self.is_mirror),
        )

        # 4. Character Density Dropdown (tk.OptionMenu)
        self.density_label: tk.Label = tk.Label(self, text="Character Map:")

        # tk.OptionMenu requires a list of options and the variable to hold the selection.
        # It calls a trace function when the variable is changed.
        self.character_dropdown: tk.OptionMenu = tk.OptionMenu(
            self,
            "self.character_var",
            *"self.density_options",  # Unpack the list of options
        )
        # Set background/relief for better visibility, as standard tk widgets are plain
        self.character_dropdown.config(relief=tk.RAISED, bg="lightgray")

        # We need to explicitly bind a trace to the variable to detect selection changes
        # self.character_var.trace_add("write", lambda *args: self.apply_changes())

        # Bind the selection event to apply changes immediately
        self.character_dropdown.bind(
            "<<ComboboxSelected>>", lambda e: self.apply_changes()
        )

    def _setup_layout(self) -> None:
        """Sets up the pack layout for the vertical control panel."""
        # Configure column 0 to allow widgets (like Checkbuttons and Dropdown) to fill horizontally
        self.grid_columnconfigure(0, weight=1)

        # Row 0: Title
        self.title_label.grid(row=0, column=0, pady=(0, 10), sticky="ew")

        self.ascii_check.grid(row=1, column=0, pady=5, sticky="w")

        # Row 1: Inverse Checkbox
        self.inverse_check.grid(row=2, column=0, pady=5, sticky="w")

        # Row 2: Mirror Checkbox
        self.mirror_check.grid(row=3, column=0, pady=5, sticky="w")

        # Row 3: Density Label (with a top margin for separation)
        self.density_label.grid(row=4, column=0, pady=(15, 5), sticky="w")

        # Row 4: Character Dropdown (fills the available width)
        self.character_dropdown.grid(row=5, column=0, pady=(0, 10), sticky="ew")

    def apply_changes(self) -> None:
        pass
