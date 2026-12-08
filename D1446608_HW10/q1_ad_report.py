# HW10 第1題：廣告成效報告
# 學號：D1446608　姓名：李宇恆


def ad_report(impressions, clicks, target=3.0):
    """計算點擊率 CTR（%），並判斷是否達到門檻 target。
    回傳 (ctr, passed)；曝光數為 0 時回傳 (None, False)。"""
    if impressions == 0:
        return (None, False)
    ctr = clicks / impressions * 100
    passed = ctr >= target
    return (ctr, passed)


# ----- 主程式：輸入與輸出都放在函式外 -----
student_id = input("請輸入學號：").strip().upper()
tail = student_id[-3:]          # 末三碼，保留字串以免前導 0 消失
a = int(tail[0])                # 倒數第 3 位
b = int(tail[1])                # 倒數第 2 位
c = int(tail[2])                # 最後一位
s = a + b + c

ads = [
    ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
    ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
    ("影音廣告", 0, 0),
]
target = 2.5 + 0.1 * c          # 個人 CTR 門檻

print(f"學號：{student_id}")
print(f"CTR門檻：{target:.2f}%")

pass_count = 0
for name, impressions, clicks in ads:
    ctr, passed = ad_report(impressions, clicks, target=target)
    if ctr is None:
        ctr_text = "CTR=無曝光資料"
    else:
        ctr_text = f"CTR={ctr:.2f}%"
    print(f"{name}：曝光={impressions}，點擊={clicks}，{ctr_text}，達標={passed}")
    if passed:
        pass_count += 1

print(f"達標廣告數：{pass_count}")
print(f"預設門檻測試：{ad_report(1000, 30)}")
print(f"零點擊測試：{ad_report(1000, 0)}")
