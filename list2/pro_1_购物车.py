
shop_value = {
    "白菜": 3,
    "小说": 35,
    "猫粮": 80,
    "篮球": 150
}

car={}
goat = 0 #菜单目录
while 1:
    match goat:
        case 0:
            print("╔══════════════════════════════════╗")
            print("║        🛒 购物车管理系统         ║")
            print("╠══════════════════════════════════╣")
            print("║  1. 添加商品      🛍️            ║")
            print("║  2. 修改商品      ✏️            ║")
            print("║  3. 删除商品      🗑️            ║")
            print("║  4. 查询购物车    🔍            ║")
            print("║  5. 退出系统      🚪            ║")
            print("╚══════════════════════════════════╝")
            print("\n请选择操作 (1-5): ", end="")
        case 1:
            print("添加新商品:")
            for i in shop_value.items():
                print(f"商品名称:{i[0]}\t商品价格{i[1]}")
            print("请输入商品名称添加商品:")
        case 2:
            print("修改商品")
            for i in car.items():
                print(f"商品 {i[0]}\t数量{i[1][1]}\t单价{i[1][0]}\t总价{i[1][0]*i[1][1]}")

            print("请输入商品名称修改商品:")

        case 3:
            print("删除商品")
            for i in car.items():
                print(f"商品 {i[0]}\t数量{i[1][1]}\t单价{i[1][0]}\t总价{i[1][0]*i[1][1]}")

            print("请输入商品名称删除商品:")



    us_input = input()
    if goat ==0:
        match us_input:
            case "1":
                goat = 1
            case "2":
                goat = 2
            case "3":
                goat = 3
            case "4":
                goat = 4
            case "5":
                if len(car) != 0:
                    for i in car.items():
                        print(f"商品{i[0]}\t数量{i[1][1]}\t单价{i[1][0]}\t总价{i[1][0]*i[1][1]}")
                        count += i[1][0]*i[1][1]
                    print(f"总价{count}")
                exit()
    elif goat ==1:
        #寻找名称
        if us_input in shop_value.keys():
            print(f"添加商品{us_input}成功")
            #查看购物车是否有
            if car.get(us_input):
                (car[us_input])[1]+=1
            else:
                car[us_input]=[shop_value[us_input],1]
        else:
            print(f"找不到商品{us_input}")
        input()
        if us_input == "q":
            goat =0
    elif goat ==2:
        if us_input in car.keys():
            print(f"修改商品{us_input}:")
            print(f"商品数量{(car[us_input])[1]}")
            count = int(input("请输入修改之后的数量"))
            (car[us_input])[1] = count
        else:
            print(f"找不到商品{us_input}")
        if us_input == "q":
            goat =0
    elif goat ==3:
        if us_input in car.keys():
            print(f"删除商品{us_input}:成功")
            car.pop(us_input)
        else:
            print(f"找不到商品{us_input}")
        input()
        goat=0
    elif goat ==4:
        count =0
        for i in car.items():
            print(f"商品{i[0]}\t数量{i[1][1]}\t单价{i[1][0]}\t总价{i[1][0]*i[1][1]}")
            count += i[1][0]*i[1][1]
        print(f"总价{count}")
        input()
        goat =0