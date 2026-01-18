# {name:[{key:value}]}
__all__ = ["welcome"]

def welcome():
    print("--------------------")
    print("学生成绩管理系统")
    print("1.添加学生")
    print("2.修改学生")
    print("3.删除学生")
    print("4.查看学生")
    print("5.退出")
    print("--------------------")
    gn1_input_after()

def gn1_input_after():
    print("-------------------")
    name = input("请输入学生姓名:")
    yu = input("请输入学生语文成绩:")
    shu = input("请输入学生数学成绩:")
    yin = input("请输入学生英语成绩:")
    return name,[{"语文":yu},{"数学":shu},{"英语":yin}]

def gn1_input():
    print("---------------------")

if __name__ == '__main__':

    studens ={}
    goat =0
    while 1:

        match goat:
            case 0:
                welcome()
            case 1:
                pass


