from pro_3_学生管理class版本.EduManager import *

def welcome():
    print("------------------------------")
    print("欢迎来到学生成绩管理系统")
    print("1.添加学生")
    print("2.修改学生")
    print("3.删除学生")
    print("4.查看学生")
    print("5.查看所有")
    print("6.退出")
    print("--------------------------------")

def addStudent():
    print("******添加学生******")
def updateStudent():
    print("******修改学生******")

if __name__ == '__main__':
    em = EduManager()
    goat =0
    while 1:
        match goat:
            case 0:
                welcome()
            case 1:
                addStudent()
                em.addStudent()
            case 2:
                updateStudent()
                em.updateStudent()
            case 3:
                print("******删除学生******")
                em.defStudent()
            case 4:
                pass

