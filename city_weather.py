def get_advice(temperature):
    if temperature < 10:
        return "穿厚外套"
    if temperature < 20:
        return "穿外套"
    if temperature < 30:
        return "穿轻便衣物"
    if temperature < 35:
        return "注意补水"
    return "避免高温时段外出"


def get_temperature(city_temperatures, city):
    return city_temperatures.get(city)


def show_history(history):
    if history:
        print("本次查询记录：" + "、".join(history))
    else:
        print("本次暂无查询记录")
    print(f"成功查询：{len(history)}次")


def main():
    city_temperatures = {
        "青岛": 18,
        "哈尔滨": -8,
        "北京": 0,
        "上海": 26.5,
        "石家庄": 10,
        "杭州": 20,
        "广州": 30,
        "海口": 35,
    }
    history = []
    print("可查询城市：" + "、".join(city_temperatures))

    while True:
        city = input("请输入城市名，输入q结束：").strip()
        if city == "q":
            print("查询结束")
            show_history(history)
            break

        temperature = get_temperature(city_temperatures, city)
        if temperature is None:
            print("暂无该城市数据")
            continue

        print(f"{city}：{temperature:.1f}°C，建议{get_advice(temperature)}")
        history.append(city)


if __name__ == "__main__":
    main()
