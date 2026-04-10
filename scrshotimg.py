from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QPixmap
import sys
import cv2
import numpy as np


def find_img_by_shot(hwnd, template_path, threshold=0.8):
    # 直接截图然后找图返回随机坐标
    src_img = screenshot_to_cv(hwnd)

    result = match_template(src_img, template_path, threshold=0.8)
    if result is None:
        return None
    return random_pos(result[0], result[1], result[2], result[3])


def match_template(src_img, template_path, threshold = 0.8):
    # cv2图找指定路径的模板，返回位置和大小 否则返回None
    template_path = template_path.encode('utf-8')
    template_img = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)
    return find_img_by_cvimg(src_img, template_img, threshold = threshold)


def screenshot_rect(hwnd, x, y, width, height):
    # 截取指定窗口的指定区域
    
    return screenshot_to_cv(hwnd, rect=(x, y, width, height))

def screenshot_window(hwnd, save_path):
    # 截取指定窗口并保存到文件
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    screenshot = app.primaryScreen().grabWindow(hwnd)
    screenshot.save(save_path)


def find_img_by_file(src_path, template_path, threshold=0.8):
    
    # 读取源图像和模板图像
    # 找图返回位置和大小
    src_path = src_path.encode('utf-8')
    template_path = template_path.encode('utf-8')

    src_img = cv2.imdecode(np.fromfile(src_path, dtype=np.uint8), cv2.IMREAD_COLOR)
    template_img = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)

    return find_img_by_cvimg(src_img, template_img, threshold)


def find_img_by_cvimg(src_img, template_img, threshold=0.8):
    
    src_height, src_width = src_img.shape[:2]
    # 获取模板图像的宽度和高度
    template_height, template_width = template_img.shape[:2]    

    if template_width > src_width or template_height > src_height:
        print("模板图像比源图像大: 无法匹配" f"(源图像大小: {src_width}x{src_height}, 模板图像大小: {template_width}x{template_height})")
        return None

    source_gary = cv2.cvtColor(src_img, cv2.COLOR_BGR2GRAY)
    target_gary = cv2.cvtColor(template_img, cv2.COLOR_BGR2GRAY)

    try:
        result = cv2.matchTemplate(source_gary, target_gary, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            top_left = max_loc

            return top_left[0], top_left[1], template_height, template_width
        else:
            return None
    except Exception as e:
        print(f"图像匹配过程中出错: {e}")
    
    
    return None



def random_pos(x, y, template_height, template_width):
    if x is not None and y is not None:
        # 在模板图片大小范围内随机坐标
        random_x = np.random.randint(x + 2, x + template_width - 2)
        random_y = np.random.randint(y + 2, y + template_height - 2)
        # print(f"随机点击位置: ({random_x}, {random_y})")
    else:
        return None

    return random_x, random_y


def screenshot_to_cv(hwnd, rect=None):
    """
    截取指定窗口并转换为 OpenCV 格式
    
    参数:
        hwnd: 窗口句柄
    
    返回:
        OpenCV 格式的图像 (numpy array)
    """
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    
    # 截图
    if rect:
        screenshot = app.primaryScreen().grabWindow(hwnd, rect[0], rect[1], rect[2], rect[3])
        screenshot.save("debug/recttest.png")
    else:
        screenshot = app.primaryScreen().grabWindow(hwnd)
    
    # QPixmap 转换为 numpy array (OpenCV 格式)
    # 先转换为 QImage，再转为 numpy
    qimage = screenshot.toImage()
    
    # 获取图像数据
    width = qimage.width()
    height = qimage.height()
    
    # 将 QImage 转换为 numpy array (BGRA 格式)
    ptr = qimage.bits()
    ptr.setsize(qimage.byteCount())
    img = np.array(ptr).reshape(height, width, 4)  # BGRA
    
    # 转换为 BGR (OpenCV 默认格式)
    img_bgr = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    
    return img_bgr


def compare_img(img1_bgr, img2_bgr):
    if img1_bgr.shape != img2_bgr.shape:
        return False

    difference = cv2.absdiff(img1_bgr, img2_bgr)
    _, difference = cv2.threshold(difference, 30, 255, cv2.THRESH_BINARY)
    non_zero_count = np.count_nonzero(difference)

    return non_zero_count < 100  # 可以根据需要调整阈值


def has_green(image, green_threshold=100, min_area=100):
    # 分离通道
    b, g, r = cv2.split(image)
    
    # 绿色判断条件：G > R + threshold 且 G > B + threshold
    green_mask = (g > r + green_threshold) & (g > b + green_threshold)
    
    # 转换为uint8掩码
    mask = green_mask.astype(np.uint8) * 255
    
    # 去噪和轮廓检测
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    has_green = any(cv2.contourArea(contour) >= min_area for contour in contours)

    return has_green