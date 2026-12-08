# HW10 第2題：優惠碼收集
# 學號：D1446608　姓名：李宇恆


def collect_codes(raw_codes, saved=None):
    """清理優惠碼（去空白、轉大寫、略過空字串），依首次出現順序去重。
    以 saved 為起點（未提供時為空串列），一律回傳新串列，不修改傳入的資料。"""
    if saved is None:
        result = []
    else:
        result = list(saved)    # 複製一份，避免改到原本的 saved
    for code in raw_codes:
        cleaned = code.strip().upper()
        if cleaned == "":
            continue
        if cleaned not in result:
            result.append(cleaned)
    return result


# ----- 主程式 -----
student_id = input("請輸入學號：").strip().upper()
tail = student_id[-3:]          # 保留字串，例如 "006" 才會得到 WELCOME006

saved = ["BASE"]
raw_a = [" welcome" + tail + " ", "vip" + tail, "",
         "WELCOME" + tail, "   "]
raw_b = [" new" + tail + " ", " welcome" + tail + " "]

result_a = collect_codes(raw_a, saved=saved)
result_b = collect_codes(raw_b)

print(f"學號：{student_id}")
print(f"活動A：{result_a}")
print(f"活動B：{result_b}")
print(f"原始saved：{saved}")
print(f"原始raw_a：{raw_a}")
print(f"空資料：{collect_codes([])}")
