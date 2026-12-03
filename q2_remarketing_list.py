# HW11 | 姓名：陳竑妤 | 學號：D1466032 | 第二題：再行銷邀請名單

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,        "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,        "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,         "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                "unsubscribed": False},
]

# 測試一
MAX_SENDS = 3
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    i += 1
    checked += 1

    if pid in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= cost
        sent_ids.append(pid)

    print(pid, "狀態:", status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining)
print("已檢查筆數:", checked, "未檢查筆數:", len(candidates) - checked)

print("-" * 40)

# 測試二
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    i += 1
    checked += 1

    if pid in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= cost
        sent_ids.append(pid)

    print(pid, "狀態:", status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining)
print("已檢查筆數:", checked, "未檢查筆數:", len(candidates) - checked)
