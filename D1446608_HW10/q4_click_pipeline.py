# HW10 第4題：點擊數清理與排名
# 學號：D1446608　姓名：李宇恆


def select_clicks(raw_clicks, min_clicks=10):
    """用 map/filter/lambda 清理點擊資料，回傳 (numbers, qualified)。
    numbers：去空白、去掉空字串、轉整數（保留 0、重複值與原順序）。
    qualified：numbers 中 >= min_clicks 的值。不修改 raw_clicks。"""
    numbers = list(map(int, filter(None, map(lambda x: x.strip(), raw_clicks))))
    qualified = list(filter(lambda n: n >= min_clicks, numbers))
    return (numbers, qualified)


def print_result(numbers, qualified, min_clicks):
    """在函式外處理排序與名次輸出（依題目要求排序放在 select_clicks 外）。"""
    print(f"點擊門檻：{min_clicks}")
    print(f"清理結果：{numbers}")
    print(f"合格結果：{qualified}")
    print(f"合格筆數：{len(qualified)}")
    print(f"合格合計：{sum(qualified)}")
    if not qualified:
        print("無符合門檻的素材")
    ranked = sorted(qualified, reverse=True)   # sorted 為穩定排序，同分依出現順序
    for rank, value in enumerate(ranked, start=1):
        print(f"第{rank}名：{value}次")


# ----- 主程式 -----
student_id = input("請輸入學號：").strip().upper()
tail = student_id[-3:]
a = int(tail[0])
b = int(tail[1])
c = int(tail[2])

raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ",
              "   ", str(15 + c), str(5 + b)]
min_clicks = 5 + b

print(f"學號：{student_id}")
numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)
print_result(numbers, qualified, min_clicks)

print("----- 門檻 100 測試 -----")
numbers100, qualified100 = select_clicks(raw_clicks, min_clicks=100)
print(f"門檻100合格結果：{qualified100}")
print_result(numbers100, qualified100, 100)
