class Student:
    def __init__(self,name,age,id):
        self.name=name
        self.age=age
        self.id=id
    def introduce(self):
        print(f"我是{self.name},学号{self.id}，今年{self.age}")
    def update_age(self,age):
        self.age=age
    def get_info(self):
        print(f"姓名：{self.name}，年龄:{self.age},学号：{self.id}")


stu1=Student('Lcy',23,1)
stu1.introduce()
stu2=Student('xx',23,2)
stu2.introduce()

stu1.update_age(24)
stu1.get_info()