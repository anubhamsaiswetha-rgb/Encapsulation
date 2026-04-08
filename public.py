class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
stu =student("swetha",97)
print(stu.name)
print(stu.marks)
stu.name="sai"
stu.marks=98
print(stu.name)
print(stu.marks)