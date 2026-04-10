# 常用的基本函数
from window import find_window_by_title, set_window_position, click_window
from scrshotimg import screenshot_window, find_img_by_shot, screenshot_rect, compare_img,screenshot_to_cv,match_template,random_pos,has_green
import time,os
pic_path = "pic/"

# 70， 30， 50， 10 左上角坐标rect

def is_moving(hwnd):
    # 判断是否在移动，方法是连续截图两次比较，如果不同则认为在移动
    p1 = screenshot_rect(hwnd, 70, 30, 50, 10)
    time.sleep(1)
    p2 = screenshot_rect(hwnd, 70, 30, 50, 10)
    return not compare_img(p1, p2)


def has_img(hwnd, img_name):
    # 找图返回是否找到
    x, y = base_img(hwnd, img_name)
    if x is not None and y is not None:
        return True
    return False

def has_img_nogary(hwnd, img_name):
    # 找图返回是否找到
    x, y = base_img(hwnd, img_name, 0.96)
    if x is not None and y is not None:
        return True
    return False

def get_img_pos(hwnd, img_name):
    # 找图返回坐标
    x, y = base_img(hwnd, img_name)
    if x is not None and y is not None:
        return x, y
    return None, None


def click_img(hwnd, img_name):
    # 找图并点击返回是否成功
    x, y = base_img(hwnd, img_name)
    if x is not None and y is not None:
        click_window(hwnd, x, y)
        return True
    return False

def click_img_by_pos(hwnd, x, y):
    # 点击指定坐标
    if x is not None and y is not None:
        click_window(hwnd, x, y)
        return True
    return False

def base_img(hwnd, img_name, threshold = 0.85):
    path = pic_path + img_name + ".png"
    if not os.path.exists(path):
        print(f"图片不存在: {path}")
        return False
    # 找图并返回随机坐标
    if hwnd:
        result = match_template(screenshot_to_cv(hwnd), path, threshold = threshold)
        if result:
            x, y = random_pos(result[0], result[1], result[2], result[3])
            return x, y
    return None, None

def get_img_pos_not_random(hwnd, img_name):
    # 图片是否存在
    path = pic_path + img_name + ".png"
    if not os.path.exists(path):
        print(f"图片不存在: {path}")
        return None, None
    # 找图并返回坐标
    if hwnd:
        result = match_template(screenshot_to_cv(hwnd), path, threshold=0.8)
        if result:
            return result[0], result[1]
    return None, None


def find_top_img(hwnd, img_name, min_x = 0):
    # 图片是否存在
    path = pic_path + img_name + ".png"
    if not os.path.exists(path):
        print(f"图片不存在: {path}")
        return False
    
    if hwnd is None:
        return False
    
    # 找图返回第一个找到的图的坐标
    src_img = screenshot_to_cv(hwnd)

    src_y = src_img.shape[0]
    re_x, re_y = None, None
    while True:
        # 截取src_img的上半部分进行匹配
        rect = (0, 0, src_img.shape[1], src_y)
        tem_src = src_img[rect[1]:rect[1]+rect[3], rect[0]:rect[0]+rect[2]]
        
        result = match_template(tem_src, path, threshold=0.8)
        if result and result[0] > min_x:
            re_x, re_y = random_pos(result[0], result[1], result[2], result[3])
            src_y = result[1] + result[3] // 2  # 继续在上半部分寻找，直到找到最上面的图
        else:
            break

    if re_x is not None and re_y is not None:
        click_window(hwnd, re_x, re_y)
        return True

    return False

def click_all_but(hwnd):
    dir_path = "but/"
    src_img = screenshot_to_cv(hwnd)
    for file_name in os.listdir(dir_path):
        if file_name.endswith(".png"):
            path = dir_path + file_name
            result = match_template(src_img, path, threshold=0.8)
            if result:
                # print("通用按钮：" + file_name)
                x, y = random_pos(result[0], result[1], result[2], result[3])
                click_window(hwnd, x, y)

                if file_name == "剧情跳过按钮.png":
                    time.sleep(0.6)
                    click_window(hwnd, 403, 313) # 确认按钮背景透明，难点到
                return True
    return False



def find_rect_img(hwnd, img_name, rect, click=False):
    # 图片是否存在
    path = pic_path + img_name + ".png"
    if not os.path.exists(path):
        print(f"图片不存在: {path}")
        return False
    
    if hwnd is None:
        return False
    
    # 找图返回第一个找到的图的坐标
    src_img = screenshot_to_cv(hwnd, rect=rect)
    result = match_template(src_img, path, threshold=0.8)
    if result:
        x, y = random_pos(result[0], result[1], result[2], result[3])
        if click:
            click_window(hwnd, rect[0] + x, rect[1] + y)
        return True

    return False

def if_find_img_green(hwnd, img_name, threshold = 0.85):
    path = pic_path + img_name + ".png"
    if not os.path.exists(path):
        print(f"图片不存在: {path}")
        return False
    # 找图并返回随机坐标
    screenshot = screenshot_to_cv(hwnd)
    if hwnd:
        result = match_template(screenshot, path, threshold = threshold)
        if result:
            x, y = random_pos(result[0], result[1], result[2], result[3])
            rect = (0, 0, result[2], result[3])
            tem_src = screenshot[rect[1]:rect[1]+rect[3], rect[0]:rect[0]+rect[2]]


            has = has_green(tem_src, green_threshold=100, min_area=100)

            print("has_green------------" + str(has))


            return x, y
    return None, None