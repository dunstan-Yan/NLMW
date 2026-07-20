import panda3d.core as p3c
class Label:
    def __init__(self,name,color,place,size,text,text_color):
        #place=(x,y)为中心点，size=(x,y)为x轴长度于y轴长度，color为(a,b,c)
        self.name=name
        self.color=color
        self.place=place
        self.size=size
        slef.text=text
        self.text_color=text_color
        self.text_size=text_size
        self.obj=p3c.CardMaker(name)
        left=place[0]-size[0]/2
        right=place[0]+size[0]/2
        bottom=place[1]-size[1]/2
        top=place[1]+size[1]/2
        self.obj.setFrame(left,right,bottom,top)
        self.obj.setColor(color[0],color[1],color[2],1)
        self.text_obj=p3c.TextNode(name+"_text")
        self.text_obj.setText(text)
        self.text_obj.setTextColor(text_color[0],text_color[1],text_color[2],1)
        self.text_obj.setTextScale(self.calc_text_scale())

    def calc_text_scale(self):
        return min(self.size[0]/self.text_obj.getWidth,self.size[1]/1.0)

    def revise_text(self,new_text):
        self.text_obj.setText(new_text)


class Button(Label):
    def __init__(self,name,color,place,size,text,text_color,command=None):
        super().__init__(name,color,place,size,text,text_color)
        self.command=command

    def revise_command(self,new_command):
        self.command=new_command

    def run(self,event):
        





