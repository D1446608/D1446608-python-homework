# HW10 第3題：遞迴計算累計廣告費
# 學號：D1446608　姓名：李宇恆


def cumulative_spend(daily_spend, n):
    """以遞迴計算前 n 天的累計花費；n == 0 為終止條件。
    函式內不使用迴圈、sum、map 或生成式，也不修改傳入的串列。"""
    if n == 0:
        return 0
    return cumulative_spend(daily_spend, n - 1) + daily_spend[n - 1]


# ----- 主程式 -----
student_id = input("請輸入學號：").strip().upper()
tail = student_id[-3:]
a = int(tail[0])
b = int(tail[1])
c = int(tail[2])
s = a + b + c

daily_spend = [100 + 10 * a, 150 + 10 * b, 0,
               200 + 10 * c, 50 + 10 * s]
n = 3 + c % 3

print(f"學號：{student_id}")
print(f"每日費用：{daily_spend}")
print(f"指定n：{n}")
print(f"指定前{n}天累計：{cumulative_spend(daily_spend, n)}元")
for k in range(0, 6):
    print(f"前{k}天累計：{cumulative_spend(daily_spend, k)}元")
print(f"空資料：{cumulative_spend([], 0)}元")
