#该文件用于管理各类型几何体
import math
class GeometricSolid:
    def __init__(self):
        self.solid_type = None
        self.params = {}
        self.is_created = False
        self.volume = None
        self.surface_area = None

    def create_cube(self, a, b, c):#创建长方体
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("边长必须为正数")
        self.solid_type = "长方体"
        self.params = {"a": a, "b": b, "c": c}
        self.volume = a * b * c
        self.surface_area = 2 * (a * b + b * c + a * c)
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def create_cylinder(self, r, h):#创建圆柱
        if r <= 0 or h <= 0:
            raise ValueError("半径和高必须为正数")
        self.solid_type = "圆柱"
        self.params = {"r": r, "h": h}
        self.volume = math.pi * r * r * h
        self.surface_area = 2 * math.pi * r * (r + h)
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def create_ellipsoid(self, a, b, c):#创建椭圆球
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("半轴必须为正数")
        self.solid_type = "椭圆球"
        self.params = {"a": a, "b": b, "c": c}
        self.volume = (4 / 3) * math.pi * a * b * c
        # 表面积近似公式
        p = 1.6075
        self.surface_area = 4 * math.pi * (
                (a ** p * b ** p + a ** p * c ** p + b ** p * c ** p) / 3
        ) ** (1 / p)
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def create_cone(self, r, h):#圆锥
        if r <= 0 or h <= 0:
            raise ValueError("半径和高必须为正数")
        self.solid_type = "圆锥"
        self.params = {"r": r, "h": h}
        l = math.sqrt(r * r + h * h)  # 母线
        self.volume = (1 / 3) * math.pi * r * r * h
        self.surface_area = math.pi * r * (r + l)
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def create_sphere(self, r):
        """创建球：半径r"""
        if r <= 0:
            raise ValueError("半径必须为正数")
        self.solid_type = "球"
        self.params = {"r": r}
        self.volume = (4 / 3) * math.pi * r ** 3
        self.surface_area = 4 * math.pi * r ** 2
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def create_hemisphere(self, r):
        """创建半球：半径r"""
        if r <= 0:
            raise ValueError("半径必须为正数")
        self.solid_type = "半球"
        self.params = {"r": r}
        self.volume = (2 / 3) * math.pi * r ** 3
        self.surface_area = 3 * math.pi * r ** 2  # 包括底面
        self.is_created = True
        print(f"创建{self.solid_type}成功！")
        return self

    def destroy(self):#删除几何体
        if not self.is_created:
            print("当前没有已创建的几何体")
            return
        print(f"拆除{self.solid_type}！")
        self.solid_type = None
        self.params = {}
        self.is_created = False
        self.volume = None
        self.surface_area = None

    def info(self):#查询
        if not self.is_created:
            print("当前没有已创建的几何体")
        else:
            print(f"类型: {self.solid_type}")
            print(f"参数: {self.params}")
            print(f"体积: {self.volume:.2f}")
            print(f"表面积: {self.surface_area:.2f}")

    def get_V(self):#体积
        return self.volume if self.is_created else None

    def get_S(self):#表面积
        return self.surface_area if self.is_created else None