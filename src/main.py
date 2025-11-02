"""
Camera App that turns video into Ascii values.
"""

import ascii_vision


def main() -> None:
    app = ascii_vision.App()
    app.mainloop()


if __name__ == "__main__":
    main()
