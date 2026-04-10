from window import find_window_by_title, set_window_position, click_window
from scrshotimg import screenshot_window, find_img_by_shot
from qi_hao import qi_hao
from dayliy import dayliy

debug_path = "debug/"

def qi_hao_main(i, hwnd):
    print("这是一个起号函数")
    qi_hao(i, hwnd)


def dayliy_main(i, hwnd):
    print("这是一个日常函数")
    dayliy(i, hwnd)

def run_main(i, hwnd):
    # qi_hao(i, hwnd)
    dayliy(i, hwnd)

from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QPixmap
import sys
import multiprocessing

def test():
    QApplication(sys.argv)
    hwnds = []

    for i in range(5):
        title = "[#] [mh" + str(i + 1) + "] 梦幻西游：时空 [#]"
        print(f"正在查找窗口: {title}")
        hwnd = find_window_by_title(title)
        hwnds.append(hwnd)
        if hwnd:
            set_window_position(hwnd, 0 + i % 3 * 630, i // 3 * 510, tar_height=510)# 630 * 510
        else:
            print(f"没有找到窗口: {title}")


    processes = []
    
    test = False
    if test:
        index = 4
        processes.append(multiprocessing.Process(target=run_main, args=(index, hwnds[index - 1])))
    else:
        for i, hwnd in enumerate(hwnds):
            if hwnd:
                processes.append(multiprocessing.Process(target=run_main, args=(i + 1, hwnd)))
            else:
                print(f"无法截图，窗口未找到: mh{i + 1}")


    for p in processes:
        p.start()

    for p in processes:
        p.join()

    
    return 






def main():
    test()


if __name__ == "__main__":
    main()