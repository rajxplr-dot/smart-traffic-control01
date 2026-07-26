# Smart AI Traffic Control

Hi Rajnish Kumar 👋

Welcome to your first coding journey with this project. This repository contains a beginner-friendly Python/OpenCV project that reads a traffic video, detects moving vehicles, estimates traffic density, and changes a traffic signal based on that density.

## What this project teaches you

By studying and running this project, you will learn:

- **Python basics**: variables, conditions, loops, functions, and imports.
- **Computer vision basics**: reading video frames, resizing images, drawing text and shapes, and detecting moving objects.
- **AI/ML project thinking**: converting a real-world problem into small logical steps.
- **Traffic signal logic**: using vehicle count and density to decide red, yellow, or green signals.

## Files in this repository

| File | Purpose |
| --- | --- |
| `smart_ai_champion.py` | Main Python program for vehicle detection and signal control. |
| `traffic.mp4` | Input traffic video expected by the program. Add this file locally before running the app. |

## Requirements

Install Python 3, then install the required Python packages:

```bash
pip install opencv-python numpy
```

## How to run

1. Put a traffic video named `traffic.mp4` in the project folder.
2. Run the program:

```bash
python smart_ai_champion.py
```

3. Use these keyboard controls while the video window is active:

| Key | Action |
| --- | --- |
| `e` | Simulate an emergency vehicle and force the signal to green. |
| `n` | Turn off emergency mode. |
| `Esc` | Exit the program. |

## Beginner learning path

If you are totally confused, follow this order instead of trying to learn everything at once:

1. **Week 1: Python foundation**
   - Learn variables, lists, dictionaries, loops, and `if/else`.
   - Practice by writing small programs like calculators and number games.

2. **Week 2: Functions and files**
   - Learn how to split code into functions.
   - Learn how to read input files and handle errors.

3. **Week 3: NumPy basics**
   - Learn arrays, shapes, slicing, and simple math operations.
   - This helps because images and videos are stored as arrays.

4. **Week 4: OpenCV basics**
   - Read an image.
   - Show an image.
   - Draw a rectangle, circle, and text.
   - Read a video frame by frame.

5. **Week 5: Understand this project**
   - Read `smart_ai_champion.py` from top to bottom.
   - Change one value at a time, such as vehicle area threshold or signal timer.
   - Observe how the output changes.

6. **Week 6: Improve the project**
   - Add comments.
   - Move repeated logic into functions.
   - Add a `requirements.txt` file.
   - Try YOLO or another object detection model after understanding the basics.

## Simple explanation of the program

The program works like this:

1. Open `traffic.mp4`.
2. Read one frame at a time.
3. Select the road area from the frame.
4. Detect moving objects using background subtraction.
5. Count large moving objects as vehicles.
6. Convert vehicle count into traffic density.
7. Select signal color based on vehicle count.
8. Show the video, signal panel, and density graph.

## Good first tasks for you

Try these small changes first:

- Change the signal timer values.
- Change the text shown on the screen.
- Change the color of rectangles around vehicles.
- Print the vehicle count in the terminal.
- Add comments above every important block of code.

Do not worry if everything feels confusing at first. Coding becomes clear through small daily practice, not by learning everything in one day.
