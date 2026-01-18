import pyautogui
import time


pyautogui.FAILSAFE = True

print("DO NOT TOUCH keyboard or mouse for 7 seconds")
time.sleep(7)

# Open Spotlight
pyautogui.keyDown("command")
pyautogui.press("space")
pyautogui.keyUp("command")

time.sleep(2)


pyautogui.write("Safari", interval=0.2)
time.sleep(0.5)
pyautogui.press("enter")
