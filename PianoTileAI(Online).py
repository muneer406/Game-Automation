from pyautogui import *
import pyautogui
import keyboard
import time
import random
import win32api, win32con

print("3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    time.sleep(0.1)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)

while keyboard.is_pressed('q') == False:
    print("done!")
    if pyautogui.pixel(585,475)[0] == 0:
        click(585,475)
    if pyautogui.pixel(715,475)[0] == 0:
        click(715,475)
    if pyautogui.pixel(845,475)[0] == 0:
        click(845,475)
    if pyautogui.pixel(950,475)[0] == 0:
        click(950,475)