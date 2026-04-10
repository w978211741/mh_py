
from enum import Enum

from base import has_img, click_img, is_moving, get_img_pos,click_img_by_pos,find_top_img,click_all_but,find_rect_img,get_img_pos_not_random,if_find_img_green
import time
from gamec import GameController, GameScene



global global_activity_dict # 日常活动 true是要做，false是完成
global global_current_activity # 日常活动 当前活动名称
global_current_activity = "二重影-侠士" # test
global global_has_task   # 各种任务
global global_has_gold_map # 藏宝图
global global_index # 窗口序号

global global_zhua_gui # 上来先抓两组鬼 true是要抓鬼，false是完成
global global_zhua_guing # 弃用
global global_zhua_gui_max
global_zhua_gui_max = 2

global global_teaming_falg
global_teaming_falg = 0 # 0未组队，1组队中，2在队伍中，3退队中

global global_team_leader
global_team_leader = 1

global global_zhua_gui_count
global_zhua_gui_count = 0 # 抓鬼次数计数



# 任务名称左上角+170 50 是按钮位置，范围30*30

def dayliy(index, hwnd):

    global global_index
    global_index = index
    main_game_loop(hwnd)


def main_action(controller):
    print("执行主场景操作, 这里处理各种活动，直到任务栏无任务，界面无提示")

    if has_img(controller.hwnd, "挂机按钮") is False:
        return

    count = 10 # 最多走20s
    while count:
        if is_moving(controller.hwnd):
            print("正在移动中...")
            time.sleep(2)
            count -= 1
            continue
        break

    if has_img(controller.hwnd, "组队求助"):
        print("需要组队")
        global global_has_task
        global_has_task = False

    if find_top_img(controller.hwnd, "任务通用按钮", min_x=400): # 点最上面一个 只处理屏幕右侧的
        print("点击任务通用按钮")
        time.sleep(0.5)
        return

    if has_img(controller.hwnd, "挖藏宝图"):
       if click_img(controller.hwnd, "使用藏宝图按钮"):
            print("使用按钮")
            time.sleep(5)
            return

    if all_click_but(controller.hwnd):
        return
    
    global global_teaming_falg
    if global_current_activity in global_activity_dict and global_activity_dict[global_current_activity] is False and global_teaming_falg == 2:
        print("当前任务失败，退出副本:退出队伍")
        # 退出队伍就能退出副本了
        # 回到
        click_img_by_pos(controller.hwnd,23,23)
        time.sleep(0.5)
        click_img(controller.hwnd, "地图-长安城")
        time.sleep(0.5)
        global_teaming_falg = 3

    
    if global_teaming_falg == 1:# 0未组队，1组队中，2在队伍中，3退队中
        if global_index == global_team_leader:
            # 队长点击队伍按钮开始组队
            click_img_by_pos(controller.hwnd, 600, 75)
            time.sleep(1)
        else:
            if click_img(controller.hwnd, "队员接受邀请"):
                global_teaming_falg = 2
                time.sleep(1)
            else:
                print("组队中，队员等待")
                time.sleep(1)
        
    if global_teaming_falg == 2 and global_index != global_team_leader:
        print("组队中，队员不干活")
        time.sleep(10)
        return
    
    if global_teaming_falg == 3:# 0未组队，1组队中，2在队伍中，3退队中
        # 点击队伍按钮开始退队
        click_img_by_pos(controller.hwnd, 600, 75)
        time.sleep(1)
        return
                    
    if global_has_task:# 某些活动会产生日常任务
        if click_img(controller.hwnd, "任务按钮"):
            time.sleep(1)
            return
    
    for flag in global_activity_dict.values():
        if flag:
            if click_img(controller.hwnd, "活动按钮"):
                print("主界面无任务， 无提示, 进入活动界面")
                time.sleep(3)
                return
            
    global global_has_gold_map
    if global_has_gold_map:
        print("挖宝")
        if click_img(controller.hwnd, "包裹按钮"):
            time.sleep(1)
            if click_img(controller.hwnd, "藏宝图"):
                time.sleep(0.5)
                if click_img(controller.hwnd, "使用藏宝图按钮"):
                    time.sleep(0.5)
                    return
            else:
                if click_img(controller.hwnd, "关闭摆摊按钮"):
                    time.sleep(0.5)
                    global_has_gold_map = False
                    return


    print("主界面无任务， 无提示, 无任务， 无活动")
    
    return

def task_action(controller):
    print("执行任务场景操作")

    global global_has_task
    global_has_task = True

    d1 = True
    s1 = True
    s2 = True
    global global_current_activity # 日常活动 当前活动名称
    global global_activity_dict
    global_activity_dict[global_current_activity] = False
    while True:
        if global_activity_dict[global_current_activity] is False and has_img(controller.hwnd, "马上传送按钮"):
            if click_img(controller.hwnd, "放弃任务按钮"):
                print("失败，任务结束")
                time.sleep(0.5)
                click_img(controller.hwnd, "确定继续抓鬼按钮")
                time.sleep(0.5)
                click_img(controller.hwnd, "关闭任务按钮")
                global_has_task = False
                time.sleep(1)
            return

        if click_img(controller.hwnd, "马上传送按钮"):
            time.sleep(1)
            if has_img(controller.hwnd, "升级推荐"):
                click_img(controller.hwnd, "关闭升级推荐按钮")
                global_has_task = False
                time.sleep(1)
            return
        
        if d1:
            d1 = False
            if click_img(controller.hwnd, "日常任务按钮"):
                print("点击日常任务按钮")
                time.sleep(1)
                continue
        if s1:
            s1 = False
            if click_img(controller.hwnd, "故事任务按钮"):
                print("点击故事任务按钮")
                time.sleep(1)
                continue

        if s2:
            s2 = False
            if find_top_img(controller.hwnd, "故事任务通用按钮"): # 点最上面一个
                time.sleep(1)
                continue
        break

    print("没有正在进行的任务了，返回主界面")
    if click_img(controller.hwnd, "关闭任务按钮"):
        time.sleep(0.5)
    
    global_has_task = False
    return

def activity_action(controller):
    print("执行日常活动场景操作")

    if has_img(controller.hwnd, "活动") is False:
        return

    global global_teaming_falg
    global global_current_activity # 日常活动 当前活动名称
    for task_name in global_activity_dict.keys():
        if global_activity_dict[task_name] is False:
            continue
        x, y = get_img_pos_not_random(controller.hwnd, task_name)
        if x is not None and y is not None:
            if task_name == "秘境任务":
                if has_img(controller.hwnd, "活跃0") is False:
                    print(f"{task_name}不是活跃0，已完成")
                    global_activity_dict[task_name] = False
                    continue

            if find_rect_img(controller.hwnd, "参加任务按钮", rect=[x, y, 170, 50], click=True):
                print(f"{task_name}未完成， 点击参与")
                
                global_current_activity = task_name # 更新当前活动名称
                time.sleep(0.5)
                if global_teaming_falg == 0:
                    if task_name == "抓鬼任务" or task_name == "二重影-侠士": # 需要组队
                        global_teaming_falg = 1
                return
            else:
                time.sleep(0.5)
                print(f"{task_name}已完成")
                global_activity_dict[task_name] = False
                if global_teaming_falg == 2:
                    if task_name == "抓鬼任务" or task_name == "二重影-侠士": # 需要组队
                        global_teaming_falg = 3
                        print("组队任务结束，要先退队")
                        return

    print("所有活动已完成，返回主界面")
    if click_img(controller.hwnd, "关闭物品按钮"):
        time.sleep(0.5)

    time.sleep(60)
        

def battle_scene_action(controller):
    print("执行战斗场景操作")
    if click_img(controller.hwnd, "战斗自动按钮"):
        print("战斗自动按钮")
        time.sleep(2)
    if has_img(controller.hwnd, "战斗"):
        print("正在战斗中...")
        time.sleep(5)
    time.sleep(1)

def shimen_action(controller):
    print("执行师门任务操作")
    if click_img(controller.hwnd, "师门-继续任务"):
        print("师门-继续任务")
        time.sleep(2)
        return

    if click_img(controller.hwnd, "师门-去完成"):
        print("师门-继续任务")
        time.sleep(2)
        return

    if click_img(controller.hwnd, "关闭师门任务按钮"):
        print("关闭师门任务按钮")
        time.sleep(2)
        return

def team_action(controller):
    print("队伍界面")

    global global_teaming_falg
    if global_teaming_falg == 3:# 退队
        # 点击队伍按钮开始退队
        if click_img(controller.hwnd, "退出队伍按钮"):
            print("退出队伍按钮")
            time.sleep(2)
            

        if click_img(controller.hwnd, "关闭摆摊按钮"):
            print("关闭队伍按钮")
            time.sleep(1)

        global_teaming_falg = 0# 未组队
        return

    if global_teaming_falg == 1 and global_index == global_team_leader:# 组队中
        print("队长邀请组队----")
        if click_img(controller.hwnd, "创建队伍按钮"):
            print("创建队伍按钮")
            time.sleep(2)
        if click_img(controller.hwnd, "队伍邀请按钮"):
            print("队伍邀请按钮")
            time.sleep(2)

        while True:
            if click_img(controller.hwnd, "邀请加入按钮"):
                print("队伍邀请按钮")
                time.sleep(2)
            else:
                break
            time.sleep(1)
        
        if click_img(controller.hwnd, "关闭升级推荐按钮"):
            print("关闭升级推荐按钮")
            time.sleep(2)

        wait = 10
        while wait:
            wait -= 1
            if has_img(controller.hwnd, "队伍助战") is False:
                print("没有队伍助战，组队成功")
                global_teaming_falg = 2# 队伍中
                break
            time.sleep(2)
        if click_img(controller.hwnd, "关闭摆摊按钮"):
            print("关闭队伍按钮")
            time.sleep(1)

        
    return

def keju_action(controller):
    print("科举乡试")
    if has_img(controller.hwnd, "科举乡试") is False:
        return
    
    while True:
        if has_img(controller.hwnd, "科举结束"):
            if click_img(controller.hwnd, "退出科举按钮"):
                print("退出科举按钮")
                time.sleep(1)
            break
        time.sleep(0.5)
        click_img_by_pos(controller.hwnd, 277, 223)
        time.sleep(1)

def sanjie_action(controller):
    print("三界奇缘")
    if has_img(controller.hwnd, "三界奇缘界面") is False:
        return
    
    while True:
        if has_img(controller.hwnd, "三界奇缘结束"):
            if click_img(controller.hwnd, "退出三界奇缘按钮"):
                print("退出三界奇缘按钮")
                time.sleep(1)
            break
        time.sleep(0.5)
        click_img_by_pos(controller.hwnd, 270, 213)
        time.sleep(1)

def all_click_but(hwnd):
    if has_img(hwnd, "没人卖哦"):
        if  click_img(hwnd, "关闭摆摊按钮"):
            time.sleep(1)
            return True
    
    if click_img(hwnd, "秘境失败"):
        if click_img(hwnd, "离开秘境按钮"):
            time.sleep(1)
            return True
        
    if click_img(hwnd, "师门任务完成"):
        if click_img(hwnd, "师门完成确定"):
            time.sleep(1)
            return True
        
    if click_img(hwnd, "因缘绘副本界面"):
        if click_img(hwnd, "因缘绘进入按钮"):
            time.sleep(1)
            return True

    if has_img(hwnd, "摆摊"):
        click_img_by_pos(hwnd, 316, 147)
        time.sleep(1)
    
    if  click_all_but(hwnd):
        print("点击通用按钮")
        time.sleep(1)
        return True
    
    global global_current_activity # 日常活动 当前活动名称
    global global_activity_dict
    if global_current_activity == "秘境任务" or global_current_activity == "二重影-侠士":
        if has_img(hwnd, "秘境失败"):
            if global_current_activity in global_activity_dict:
                global_activity_dict[global_current_activity] = False
                print("失败，任务结束")

    global global_zhua_gui_count
    if global_current_activity == "抓鬼任务":
        if has_img(hwnd, "是否继续抓鬼"):
            global_zhua_gui_count += 1
            if global_zhua_gui_count >= global_zhua_gui_max:
                if has_img(hwnd, "取消抓鬼按钮"):
                    print("抓鬼结束一次，停止抓鬼")
                    global_activity_dict[global_current_activity] = False
            else:
                if has_img(hwnd, "确定继续抓鬼按钮"):
                    print("抓鬼结束一次，继续抓鬼")
        return

    
    return False
    
    
def yunbiao_action(controller):
    print("正在运镖中")
    time.sleep(10)

def unknown_action(controller):
    print("未知场景")
    if all_click_but(controller.hwnd):
        return
    
    click_img_by_pos(controller.hwnd, 300, 400)


def main_game_loop(hwnd):
    """主游戏循环"""
    
    # 2. 配置场景模板
    scene_templates = {
        GameScene.MAIN_SCENE: "pic/挂机按钮.png",
        GameScene.TASK_SCENE: "pic/任务.png",
        GameScene.BATTLE_SCENE: "pic/战斗.png",
        GameScene.ACTIVITY_SCENE: "pic/活动.png",
        GameScene.SHIMEN_SCENE: "pic/师门任务界面.png",
        GameScene.YUNBIAO_SCENE: "pic/正在运镖中.png",
        GameScene.TEAM_SCENE: "pic/队伍.png",
        GameScene.KEJU_SCENE: "pic/科举乡试.png",
        GameScene.SANJIE_SCENE: "pic/三界奇缘界面.png",
    }
    
    # 3. 配置场景操作映射
    action_map = {
        GameScene.MAIN_SCENE: main_action,
        GameScene.TASK_SCENE: task_action,
        GameScene.BATTLE_SCENE: battle_scene_action,
        GameScene.ACTIVITY_SCENE: activity_action,
        GameScene.SHIMEN_SCENE: shimen_action,
        GameScene.UNKNOWN: unknown_action,
        GameScene.YUNBIAO_SCENE: yunbiao_action,
        GameScene.TEAM_SCENE: team_action,
        GameScene.KEJU_SCENE: keju_action,
        GameScene.SANJIE_SCENE: sanjie_action,
        # GameScene.SHOP_SCENE: shop_scene_action,
        # LOADING_SCENE 不需要操作，等待即可
    }

    global global_activity_dict
    # global_activity_dict = {"三界奇缘": True}
    global_activity_dict = {"抓鬼任务": True, "师门任务": True, "宝图任务": True, "三界奇缘": True,
                             "运镖任务": True, "秘境任务": True, "三界奇缘": True, "科举任务": True,
                               "帮派任务": True, "二重影-侠士": False}
    global global_has_task
    global_has_task = True
    global global_has_gold_map
    global_has_gold_map = True
    global global_zhua_gui
    global_zhua_gui = False # 默认True

    global global_zhua_guing
    global_zhua_guing = False
    global global_zhua_gui_max
    global_zhua_gui_max = 2 # 最大抓鬼次数

    global global_teaming_falg
    global_teaming_falg = 0# 0未组队，1组队中，2在队伍中，3退队中

    global global_team_leader
    global_team_leader = 1

    global global_zhua_gui_count
    global_zhua_gui_count = 0 # 抓鬼次数计数


    
    # 4. 初始化控制器
    controller = GameController(hwnd, scene_templates)
    
    # 5. 等待游戏进入稳定状态
    # print("等待游戏加载...")
    # controller.wait_for_scene(GameScene.MAIN_SCENE, timeout=60)
    
    # 6. 主循环
    running = True
    while running:
        try:
            # 更新场景识别
            scene_changed = controller.update_scene()
            
            # 执行当前场景对应的操作
            controller.execute_action_for_scene(action_map)
            
            # 等待一段时间再检查（避免CPU占用过高）
            time.sleep(1)

            if global_has_task:
                continue
                
            done = True
            for flag in global_activity_dict.values():
                if flag:
                    done = False
                    break
            if done is False:
                continue

            if global_has_gold_map:
                continue
                    
            print("全部完成，全部结束--------------------------------------")
            break

            
        except KeyboardInterrupt:
            print("用户中断")
            break
        except Exception as e:
            print(f"发生错误: {e}")
            time.sleep(2)
