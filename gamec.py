
from enum import Enum

import numpy as np
import cv2
from PyQt5.QtWidgets import QApplication
import time
from scrshotimg import find_img_by_shot, screenshot_rect, compare_img,screenshot_to_cv,find_img_by_cvimg,match_template
from base import has_img, click_img, is_moving

class GameScene(Enum):
    """游戏场景枚举"""
    UNKNOWN = 0
    MAIN_SCENE = 1       # 主界面
    STORY_SCENE = 2        # 剧情菜单
    BATTLE_SCENE = 3     # 战斗场景
    ACTIVITY_SCENE = 4       # 活动界面
    TASK_SCENE = 5    # 任务界面
    SHIMEN_SCENE = 6   # 设置界面
    YUNBIAO_SCENE = 7  # 运镖界面
    TEAM_SCENE = 8  # 队伍界面
    KEJU_SCENE = 9 # 科举界面
    SANJIE_SCENE = 10 # 三界奇缘界面
    
class GameController:

    """游戏控制器 - 管理场景识别和切换"""
    
    def __init__(self, hwnd, scene_templates):
        """
        初始化控制器
        
        参数:
            hwnd: 游戏窗口句柄
            scene_templates: 场景模板配置
            {
                GameScene.LOGIN_SCENE: "templates/login.png",
                GameScene.MAIN_MENU: "templates/main_menu.png",
                ...
            }
        """
        self.hwnd = hwnd
        self.scene_templates = scene_templates
        self.current_scene = GameScene.UNKNOWN
        self.last_scene = GameScene.UNKNOWN
        self.stable_count = 0  # 场景稳定计数器
        self.required_stable = 1  # 需要连续识别3次才算场景切换
        
        # 初始化 Qt 应用
        self.app = QApplication.instance()
        if not self.app:
            import sys
            self.app = QApplication(sys.argv)
    
    
    def capture_window(self):
        return screenshot_to_cv(self.hwnd)
    
    def match_template(self, screenshot, template_path, threshold=0.8):
        return match_template(screenshot, template_path, threshold)
        

    
    def recognize_scene(self):
        """识别当前场景"""
        screenshot = self.capture_window()
        
        best_match = GameScene.UNKNOWN
        
        for scene, template_path in self.scene_templates.items():
            result = self.match_template(screenshot, template_path)
            if result is not None and result[0] is not None and result[1] is not None:
                best_match = scene
                # print(f"✓ 识别到场景: {scene} (位置: {result[0]}, {result[1]})")
        
        return best_match
    
    def update_scene(self):
        """更新场景状态（带防抖）"""
        detected_scene = self.recognize_scene()
        
        if detected_scene == self.current_scene:
            # 场景没变，重置计数器
            self.stable_count = 0
        else:
            # 检测到新场景
            self.stable_count += 1
            
            # 连续多次识别到同一新场景，才切换
            if self.stable_count >= self.required_stable:
                self.last_scene = self.current_scene
                self.current_scene = detected_scene
                self.stable_count = 0
                print(f"[场景切换] {self.last_scene} -> {self.current_scene} ")
                return True  # 场景已切换
        
        return False  # 场景未切换
    
    def wait_for_scene(self, target_scene, timeout=30, check_interval=0.5):
        """
        等待进入指定场景
        
        参数:
            target_scene: 目标场景
            timeout: 超时时间（秒）
            check_interval: 检查间隔（秒）
        
        返回:
            True: 进入目标场景, False: 超时
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            self.update_scene()
            
            if self.current_scene == target_scene:
                print(f"✓ 已进入场景: {target_scene}")
                return True
            
            time.sleep(check_interval)
        
        print(f"✗ 超时！未能进入场景: {target_scene}")
        return False
    
    def execute_action_for_scene(self, action_map):
        """
        根据当前场景执行对应操作
        
        参数:
            action_map: 场景对应的操作函数字典
            {
                GameScene.LOGIN_SCENE: login_action,
                GameScene.MAIN_MENU: main_menu_action,
                ...
            }
        """
        if self.current_scene in action_map:
            action = action_map[self.current_scene]
            print(f"[执行操作] 当前场景: {self.current_scene}")
            return action(self)
        else:
            print(f"[警告] 未定义场景 {self.current_scene} 的操作")
            return None