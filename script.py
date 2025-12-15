import time
import re
import os
import sys
import pytesseract
import pyautogui
import pydirectinput
from pynput import keyboard

if getattr(sys, 'frozen', False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))

tesseract_path = os.path.join(base_dir, "Tesseract-OCR", "tesseract.exe")
pytesseract.pytesseract.tesseract_cmd = tesseract_path

points = []

def get_position_with_keypress(helpText):
    print(helpText)
    print("→ Select game window and press F9")
    pos = []

    def on_press(key):
        try:
            if key == keyboard.Key.f9:
                x, y = pyautogui.position()
                pos.append((x, y))
                print(f"Saved Position: {x}, {y}")
                return False
        except:
            pass

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    return pos[0]

points.append(get_position_with_keypress("Select left upper corner for screenshot position"))
time.sleep(0.5)
points.append(get_position_with_keypress("Select right lower corner for screenshot position"))

x1, y1 = points[0]
x2, y2 = points[1]
print(f"Screenshot-Area: {points}")



awake_pos = get_position_with_keypress("Select Awake-Button-Position")
print(f"Awake-Position: {awake_pos}")
stat = ""

while True:
    try:
        stat = input("Select stat (e.g. STA, STR, INT, DEX, CRIT DMG): ").strip().upper()
        break

    except (ValueError, TypeError):
        print("Not a valid input. Please input a Stat (e.g. STA, STR, INT, DEX, CRIT DMG)")


while True:
    try:
        min_value = int(input("Select min value (e.g. 11): "))
        break
    except ValueError:
        print("Not a valid input. Please input a number")


if stat == "CRIT DMG":
    pattern = r'Increased Critical Damage \+(\d+)%'
else:
    pattern = rf'{stat} \+(\d+)'
print(f"Min value: {min_value}%")
print("Starting in 3 seconds...")
time.sleep(3)


while True:
    pydirectinput.keyDown('F8')
    time.sleep(0.03)
    pydirectinput.keyUp('F8')

    time.sleep(0.15)

    img = pyautogui.screenshot(region=(x1, y1, x2 - x1, y2 - y1))
    text = pytesseract.image_to_string(img)

    values = [int(match) for match in re.findall(pattern, text)]


    total = sum(values)
    print(f"Current sum: {total}")

    if total >= min_value:
        print("Min value reached. Stopping")
        break

    pyautogui.click(awake_pos)
    time.sleep(0.2)
