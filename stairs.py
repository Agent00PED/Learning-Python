def create_christmas_tree(height):
    # สร้างต้นไม้คริสมาสต์โดยการพิมพ์รูปทรงสามเหลี่ยม
    for i in range(height):
        # การพิมพ์ช่องว่าง (สำหรับให้รูปทรงเป็นสามเหลี่ยม)
        print(" " * (height - i - 1) + "*" * (2 * i + 1))

    # พิมพ์ลำต้นของต้นคริสต์มาส
    print(" " * (height - 1) + "*")  # ลำต้นมีความสูง 1

# รับค่าความสูงจากผู้ใช้
height = int(input("Enter the height of the Christmas tree: "))

# สร้างต้นคริสมาสต์
create_christmas_tree(height)


def create_christmas_tree(height):
    # สร้างบันได
    for i in range(1, height + 1):
        # พิมพ์ช่องว่างเพื่อให้ตรงกลาง
        print(" " * (height - i) + "*" * i)

# รับค่าความสูงจากผู้ใช้
height = int(input("Enter the height of the Stairs: "))

create_christmas_tree(height)
