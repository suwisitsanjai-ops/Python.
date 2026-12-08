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
    IF total >= 500 THEN
        OUTPUT "ส่งฟรี"
    ELSE
        OUTPUT "มีค่าส่ง"
    END IF
END

START
    INPUT N
    SET total = 0
    SET i = 1
    WHILE i <= N DO
        INPUT money
        SET total = total + money
        SET i = i + 1
    END WHILE
    OUTPUT total
END

START
    INPUT N
    SET total = 0
    SET i = 1
    WHILE i <= N DO
        INPUT money
        SET total = total + money
        SET i = i + 1
    END WHILE
    IF total >= 1000 THEN
        SET discount = total*0.05
    ELSE
        SET discount = 0
    END IF
    SET net = total - discount
    OUTPUT total
    OUTPUT discount
    OUTPUT net
END