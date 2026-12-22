##22 ธันวาคม 2569
#qty = "12"
#unit_price = 2.5
#num1 = 1250
#num2 = 500
#print (num1/num2)# /หารปกติ
#print (num1//num2)# //หารปัดเศษลง
#print (num1%num2)# %หารเอาเศษ

#unit_pirce = 2.5
#pages = 1250
#per_ream = 480
#print (f"{(pages / per_ream):.2f}")
#print (pages // per_ream)
#print (pages % per_ream)

#customer = input("ชื่อลูกค้า :")
#page_count = int(input(" จํานวนกระดาษ"))
#price = float(input("ราคา"))

bw_rate = 1.50
color_rate = 8.00
binding_rate = 35.00
bw_qty = int(input("จํานวนหน้าขาวดํา : "))
color_qty = int(input("จํานวนหน้าสี : "))
binding_qty = int(input("จํานวนที่เข้าเล่ม : "))

bw_total = bw_rate * bw_qty
color_total = color_rate * color_qty
binding_total = binding_rate + binding_qty
total = bw_total + color_total + binding_total
 
print (f"ขาวดําเเผ่นละ : {bw_rate:.2f} บาท")
print (f"สีเเผนละ : {color_rate:.2f} บาท")
print (f"เข้าเล่ม เล่มละ : {binding_rate:.2f} บาท")
print (f"ราคาหน้าขาวดําทั้งหมดที่ต้องจ่าย : {bw_total:.2f} บาท")
print (f"ราคาหน้าสีทั้งหมดที่ต้องจ่าย : {color_total:.2f} บาท")
print (f"ราคาาเข้าเล่มทั้งหมดที่ต้องจ่าย : {binding_total:.2f} บาท")
print (f"ราคาทั้งหมดที่ต้องจ่าย : {total:.2f} บาท")
