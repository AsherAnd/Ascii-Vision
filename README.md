# ASCII Vision

ASCII Vision is a Python desktop application built with **Tkinter** and **OpenCV** that transforms a live camera feed or a selected video file into a real-time **ASCII art** representation.

## ✨ Features

- **Video Source Selection:** Use either your device's **webcam** or a **video file** (`.mp4`, `.avi`, etc.) as input.
- **Real-time Conversion:** Converts video frames to grayscale, then maps brightness values to a set of user-selectable ASCII characters.
- **Customization Controls:** Adjust the look of the ASCII output with controls for:
  - Toggling the **ASCII Effect** on/off.
  - **Inverting** the brightness/character mapping.
  - Adjusting the **Grayscale Threshold** to fine-tune character placement.
  - Changing **Font Size**, **Character Width**, and **Character Height** for different aesthetic effects.
  - Selecting from multiple pre-defined **Character Maps** (densities).

## 🖥️ Example

![alt text](image.png)

## 🛠️ Known Issues & Incomplete Features

### Uncompleted Features

- **Record Video:** Adding a fully functional feature to record the output video.
- **Levels Slider:** Implementing a "levels" slider as an alternative or replacement to the current "threshold" slider for finer brightness control.
- **Custom User Character Density:** Allowing users to input their own character density for a more custom look.

### Known Bugs

- **Video Mirroring:** Inability to mirror a selected video file (only works for camera input).
- **Character List Recognition:** Character lists may not be recognized correctly depending on the system's font environment, requiring a better font loading solution.

## 🚀 Getting Started

```
# Clone the repository (if not already done)
git clone https://github.com/your-username/ascii-vision.git
cd ascii-vision

# Install the required Python packages
pip install -r requirements.txt

python main.py
```
