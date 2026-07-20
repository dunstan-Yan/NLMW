import panda3d.core as p3c
import panda3d.buller as p3b
import model_class
#该文件用于模型处理、几何体处理

class Model:
    #该类是模型
    def __init__(self, Game, target, scale, pos, Hpr, parent):
        self.target_model = Game.loader.loadModel(target)
        self.game = Game
        self.scale = scale
        self.pos = pos
        self.Hpr = Hpr
        self.parent = parent

    def enable(self):#启动模型
        self.target_mpdel.setScale(scale[0], scale[1], scale[2])
        self.target_model.setPos(pos[0], pos[1], pos[2])
        self.target_model.setHpr(Hpr[0], Hpr[1], Hpr[2])
        self.target_model.reparentTo(parent)
        self.game.entities.append(self)

    def move(self, x=None, y=None, z=None):#移动模型位置
        new_pos = self.pos
        if x not is None:
            new_pos[0] = x
        if y not is None:
            new_pos[1] = y
        if z not is None:
            new_pos[2] = z
        self.pos = new_pos

    def turn(self, h=None, p=None, r=None):#旋转模型
        new_Hpr = self.Hpr
        if h not is None:
            new_pos[0] = h
        if p not is None:
            new_pos[1] = p
        if r not is None:
            new_pos[2] = r
        self.Hpr = new_Hpr

    def resize(self, x=None, y=None, z=None):#修改模型大小
        new_scale = self.scale
        if x not is None:
            new_scale[0] = x
        if y not is None:
            new_scale[1] = y
        if z not is None:
            new_scale[2] = z
        self.scale = new_scale


class Geometry:
    # 该类是几何体（使用Panda3D内置几何体）
    def __init__(self, Game, geo_type, size, color, pos, parent):
        """
        :param Game: 游戏主对象
        :param geo_type: 几何体类型 ('cube', 'sphere', 'cylinder', 'cone')
        :param size: 尺寸参数 (字典)
        :param color: 颜色 (r, g, b, a)
        :param pos: 位置 (x, y, z)
        :param parent: 父节点
        """
        self.game = Game
        self.geo_type = geo_type
        self.size = size
        self.color = color
        self.pos = pos
        self.parent = parent
        self.geom_node = None
        self.is_enabled = False
        self.create_geometry()

    def create_geometry(self):#创建几何体
        if self.geo_type == 'cube':
            # 长方体
            cm = p3c.CardMaker('cube')
            cm.setFrame(-self.size.get('x', 1) / 2, self.size.get('x', 1) / 2,
                        -self.size.get('y', 1) / 2, self.size.get('y', 1) / 2)
            self.geom_node = self.parent.attachNewNode(cm.generate())
            # 拉伸Z轴实现长方体
            self.geom_node.setScale(1, 1, self.size.get('z', 1))

        elif self.geo_type == 'sphere':
            # 球体
            self.geom_node = self.parent.attachNewNode('sphere')
            sphere = p3c.Sphere(0, 0, 0, self.size.get('r', 1))
            self.geom_node.node().addGeom(p3c.SphereGeom(sphere))

        elif self.geo_type == 'cylinder':
            # 圆柱
            self.geom_node = self.parent.attachNewNode('cylinder')
            cylinder = p3c.Cylinder(0, 0, 0, 1, self.size.get('h', 2))
            self.geom_node.node().addGeom(p3c.CylinderGeom(cylinder))
            self.geom_node.setScale(self.size.get('r', 1), self.size.get('r', 1), 1)

        elif self.geo_type == 'cone':
            # 圆锥
            self.geom_node = self.parent.attachNewNode('cone')
            cone = p3c.Cone(0, 0, 0, 1, self.size.get('h', 2))
            self.geom_node.node().addGeom(p3c.ConeGeom(cone))
            self.geom_node.setScale(self.size.get('r', 1), self.size.get('r', 1), 1)

        # 设置颜色
        if self.geom_node:
            self.geom_node.setColor(self.color[0], self.color[1], self.color[2], self.color[3])
            self.geom_node.setPos(self.pos[0], self.pos[1], self.pos[2])
            self.is_enabled = True
            self.game.entities.append(self)

    def destroy(self):#删除几何体
        if self.geom_node:
            self.geom_node.removeNode()
            self.is_enabled = False
            if self in self.game.entities:
                self.game.entities.remove(self)
            print(f"拆除{self.geo_type}几何体！")

    def move(self, x=None, y=None, z=None):#移动几何体
        if x is not None:
            self.pos[0] = x
        if y is not None:
            self.pos[1] = y
        if z is not None:
            self.pos[2] = z
        if self.is_enabled and self.geom_node:
            self.geom_node.setPos(self.pos[0], self.pos[1], self.pos[2])

    def set_color(self, r, g, b, a=1.0):#改变颜色
        self.color = (r, g, b, a)
        if self.is_enabled and self.geom_node:
            self.geom_node.setColor(r, g, b, a)