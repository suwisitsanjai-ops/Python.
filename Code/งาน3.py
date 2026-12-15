print("เริ่มโปรแกรม")
print("คำนวณรายรับรายจ่าย")
print("จบ")

# รับค่ารายรับ
income1 = float(input("รายรับจากการขายสินค้า : "))
income2 = float(input("รายรับอื่นๆ : "))

# รับค่ารายจ่าย
expense1 = float(input("รายจ่ายวัตถุดิบ : "))
expense2 = float(input("รายจ่ายอื่นๆ : "))

# คำนวณรายรับรวมและรายจ่ายรวม
totalIncome = income1 + income2
totalExpense = expense1 + expense2

# คำนวณยอดคงเหลือ
balance = totalIncome - totalExpense

# แสดงผลทศนิยม 2 ตำแหน่ง
print(f"รายรับรวม : {totalIncome:,.2f} บาท")
print(f"รายจ่ายรวม : {totalExpense:,.2f} บาท")
print(f"ยอดคงเหลือ : {balance:,.2f} บาท")