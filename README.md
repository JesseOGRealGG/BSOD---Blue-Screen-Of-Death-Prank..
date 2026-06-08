# BSOD---Blue-Screen-Of-Death-Prank..
<img width="2560" height="1600" alt="Screenshot 2026-06-08 172550" src="https://github.com/user-attachments/assets/c0e6dd16-0416-4787-84d6-4d7a0eb93dc6" />
<img width="2560" height="1600" alt="Screenshot 2026-06-08 172542" src="https://github.com/user-attachments/assets/455722f3-7059-4e9b-9272-dde0678e4121" />
<img width="2560" height="1600" alt="Screenshot 2026-06-08 172524" src="https://github.com/user-attachments/assets/be953639-5833-4ee0-aa9b-1afb89b78d5e" />
<img width="2560" height="1600" alt="Screenshot 2026-06-08 172555" src="https://github.com/user-attachments/assets/9b0ad7d4-eb7a-453b-9820-c4457ca1847f" />

These Pictures are an example.. (Disclaimer: This Contains Jump Scares with Granpas)


A Python prank application that simulates a fake system crash using fullscreen visuals, screenshots, and horror sound effects. The program captures the user's desktop and overlays it with images to create an immersive fake crash experience.

---

## Features

* Fullscreen fake desktop overlay
* Screenshot-based desktop illusion
* Sequential image transitions
* Horror-themed sound effects
* Mouse-click activated sequence
* Always-on-top fullscreen display

---

## How It Works

The program first minimizes to the desktop and captures a screenshot of the screen. It then opens a fullscreen Tkinter window displaying the screenshot as the background, making the desktop appear unchanged.

When the user clicks the screen, a sequence of images (`bsod1.png`, `bsod2.png`, etc.) and audio files is triggered, creating a fake crash or horror-style effect.

---

## File Structure

```txt
project-folder/
│── main.py
│── bsod1.png - bsod10.png
│── desktop.png
│── *.wav files
│── requirements.txt
│── README.md
```

### Main Components

* **`updateIMG()`** – Updates fullscreen images and controls transitions.
* **`initiate()`** – Starts the prank sequence and manages sounds/images.
* **Tkinter Window** – Handles fullscreen display and interaction.

---

## Technologies Used

* Python
* Tkinter
* PyAutoGUI
* Pillow (PIL)
* Winsound

---

## Installation

```bash
pip install pyautogui pillow
```

---

## How to Run

Run the script:

```bash
python main.py
```

### Usage

1. Launch the program.
2. A fullscreen desktop overlay appears.
3. Click anywhere to start the prank sequence.

---

## Requirements

* Python 3.8+
* Windows OS

---

## Note

This project is intended for entertainment purposes only. Ensure all required image and audio files are included in the project folder.
