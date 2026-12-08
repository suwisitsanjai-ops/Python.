START
INPUT quantity
SET total = 35*quantity
OUTPUT total
END

START
INPUT x
IF x >= threshold THEN
    OUTPUT "YES"
ELSE
    OUTPUT "NO"
END IF
END

START
INPUT quantity
SET total = 50*quantity
IF quantity >= 3 THEN
    SET discount = total*0.10
ELSE
    SET discount = 0
END IF
SET net = total - discount
OUTPUT net
END

START
INPUT quantity
SET total = 30*quantity

IF quantity >= 4 THEN
    SET discount = total*0.05
ELSE
    SET discount = 0
END IF
SET net = total - discount

OUTPUT total
OUTPUT discount
OUTPUT net
END

START
INPUT total
IF total >=500 THEN
    OUTPUT "ส่งฟรี"
ELSE
    OUTPUT "มีค่าส่ง"
END IF
END