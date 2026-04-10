from enum import Enum

from window import find_window_by_title, set_window_position, click_window
from scrshotimg import screenshot_window, find_img_by_shot
from base import has_img, click_img, is_moving, get_img_pos,click_img_by_pos,find_top_img,click_all_but,get_img_pos_not_random,click_all_but
import time
from gamec import GameController, GameScene


        

def all_click_but(hwnd):
    if has_img(hwnd, "没人卖哦"):
        if  click_img(hwnd, "关闭摆摊按钮"):
            time.sleep(1)
            return
    if  click_all_but(hwnd):
        print("点击通用按钮")
        time.sleep(1)
        return


def qi_hao(index, hwnd):
    while True:
        # 如果有法术按钮，点了再点 -215 + 55
        x, y = get_img_pos_not_random(hwnd, "法术按钮")
        if x is not None and y is not None:
            click_img_by_pos(hwnd, x, y)
            time.sleep(1)
            click_img_by_pos(hwnd, x - 215, y - 55)
            time.sleep(1)

        all_click_but(hwnd)

        time.sleep(5)

    pass