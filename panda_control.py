import panda3d.core as p3c
from direct.showbase.ShowBase import ShowBase
#该文件内容为构建整体渲染引擎

class FPS_Camera:
    #该类是第一人称视角画面处理
    def __init__(self,x,y,z):
        self.camera = base.camera
        self.yaw = 0
        self.pitch = 0
        self.sensitivity = 3
        self.last_x = 0
        self.last_y = 0
        self.props = p3c.WindowProperties()
        base.win.requestProperties(self.props)
        self.first_mouse = True
        self.mouse_enabled = False
        self.camera.setPos(x,y,z)
        base.taskMgr.add(self.update, "update")

    def enable_mouse_control(self):#启用鼠标控制
        self.mouse_enabled = True
        self.props.setCursorHidden(True)
        base.win.requestProperties(self.props)
        self.first_mouse = True

    def disable_mouse_control(self):#禁用鼠标控制
        self.mouse_enabled = False
        self.props.setCursorHidden(False)
        base.win.requestProperties(self.props)

    def reset_mouse_to_center(self):#鼠标位置居中
        if base.win:
            window_width = base.win.getXSize()
            window_height = base.win.getYSize()
            self.center_x = window_width // 2
            self.center_y = window_height // 2
            base.win.movePointer(0, self.center_x, self.center_y)
            self.last_x = 0
            self.last_y = 0
            self.first_mouse = True

    def update(self, task):#实时更新
        if not self.mouse_enabled:
            return task.cont
        if base.mouseWatcherNode.hasMouse():
            x = base.mouseWatcherNode.getMouseX()
            y = base.mouseWatcherNode.getMouseY()
            if self.first_mouse:
                self.last_x = x
                self.last_y = y
                self.first_mouse = False
                return task.cont
            dx = x - self.last_x
            dy = y - self.last_y
            if abs(dx) < 0.001 and abs(dy) < 0.001:
                return task.cont
            self.yaw += dx * self.sensitivity
            self.pitch -= dy * self.sensitivity
            self.pitch = max(-89, min(89, self.pitch))
            if self.yaw > 360:
                self.yaw -= 360
            elif self.yaw < 0:
                self.yaw += 360
            rad_yaw = math.radians(self.yaw)
            rad_pitch = math.radians(self.pitch)
            front = p3c.Vec3()
            front.x = math.cos(rad_yaw) * math.cos(rad_pitch)
            front.y = math.sin(rad_yaw) * math.cos(rad_pitch)
            front.z = math.sin(rad_pitch)
            front.normalize()
            target = self.camera.getPos() + front
            self.camera.lookAt(target)
            if abs(x) > 0.1 or abs(y) > 0.1:
                self.reset_mouse_to_center()
        return task.cont


class MyGame(ds.ShowBase):
    #该类是主渲染引擎控制
    def __init__(self):
        ShowBase.__init__(self)
        base.disableMouse()
        self.hud = self.aspect2d.attachNewNode('HUD')
        self.drawer = std_class.game_control.ShapeDrawer(self.hud)
        self.chinese_font = self.loader.loadFont('simsun.ttc')
        self.entities=[]
        self.UI_dict={}
        self.game_map=None

        self.fps_camera = std_class.game_control.FPS_Camera(0,0,2.7)
        self.cam_pos=[0,0,2.7]
        self.camera.setPos(0,0,2.7)

        self.taskMgr.add(self.update, "update")

        # 在初始化代码中尝试启用默认光照
        self.setFrameRateMeter(True)
        # 添加环境光
        alight = p3c.AmbientLight('alight')
        alight.setColor((0.5, 0.5, 0.5, 1))
        alnp = self.render.attachNewNode(alight)
        self.render.setLight(alnp)
        # 添加方向光
        dlight = p3c.DirectionalLight('dlight')
        dlight.setColor((0.5, 0.5, 0.5, 1))
        dlnp = self.render.attachNewNode(dlight)
        dlnp.setHpr(0, -60, 0)
        self.render.setLight(dlnp)

        self.event_queue=[]
        self.events=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","1","2","3","4","5","6","7","8","9","0","mouse1","mouse2","mouse3","wheel-up","wheel-down"]
        for s in self.events:
            self.accept(s,self.event_update,extraArgs=[s])

    def
    def update(self,task):#实时更新，作为主游戏程序（main_game.py）的接口
        return Task.cont



