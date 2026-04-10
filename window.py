
import time

import win32gui
import win32api
import win32con,win32ui

def find_window_by_title(title):
    # 使用pywin 查找指定标题的窗口
    
    # meiju窗口列表
    windows = []
    
    def enum_windows_callback(hwnd, windows):
        if win32gui.IsWindowVisible(hwnd) and title in win32gui.GetWindowText(hwnd):
            windows.append(hwnd)
        return True

    win32gui.EnumWindows(enum_windows_callback, windows)

    for hwnd in windows:
        print(f"Found window: {win32gui.GetWindowText(hwnd)} (HWND: {hwnd})")

    if len(windows) == 1:
        return windows[0]

    return None


def set_window_position(hwnd, x, y, tar_height = 510):
    # 设置窗口高度为屏幕高度的一半

    rect = win32gui.GetWindowRect(hwnd)
    print(f"Current window rect: {rect}")


    # tar_height = int(1080 / 2) # 目标高度为屏幕高度的一半，减去30像素的边框
    tar_width = int((tar_height - 30)/ 3 * 4) # 成比例才能设置成功

    win32gui.SetWindowPos(hwnd, None, x, y, tar_width, tar_height, win32con.SWP_NOZORDER)

    time.sleep(0.5)
    rect = win32gui.GetWindowRect(hwnd)
    print(f"Current window rect: {rect}")

    return


def click_window(hwnd, x, y):
    # 模拟点击窗口
    lParam = (y << 16) | x
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lParam)
    time.sleep(0.1)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONUP, 0, lParam)


