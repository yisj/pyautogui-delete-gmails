import pyautogui
from tqdm import tqdm
import time
import keyboard



for _ in tqdm(range(30)):
    if keyboard.is_pressed("esc"):   # ESC 누르면 중지
        print("\n[중단됨] ESC 키 입력 감지")
        break
    pyautogui.moveTo(x=281, y=214,duration=0.5)
    time.sleep(0.5)
    pyautogui.click()

    if keyboard.is_pressed("esc"):   # ESC 누르면 중지
        print("\n[중단됨] ESC 키 입력 감지")
        break
    pyautogui.moveTo(x=419, y=212, duration=0.5)
    time.sleep(0.5)
    pyautogui.click()
    time.sleep(1)
