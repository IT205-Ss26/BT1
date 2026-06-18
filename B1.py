# ==========================================
# PHẦN 1: PHÂN TÍCH LỖI (CODE REVIEW)
# ==========================================

# Câu 1:
# Lỗi AttributeError xảy ra vì trong Warrior.__init__()
# lập trình viên chỉ khởi tạo:
#
# self.bonus_armor = bonus_armor
#
# mà không gọi constructor của lớp cha Character.
#
# Do đó các thuộc tính:
# self.name
# self.hp
# self.attack_power
#
# không được tạo ra.
#
# Khi chương trình chạy:
#
# print(f"Chiến binh {w1.name} xuất trận!")
#
# Python không tìm thấy thuộc tính name nên sinh:
#
# AttributeError:
# 'Warrior' object has no attribute 'name'
#
# Cú pháp bị thiếu là:
#
# super().__init__(name, hp, attack_power)


# Câu 2:
# Nếu không dùng super() vẫn có thể gọi trực tiếp:

# Character.__init__(
#     self,
#     name,
#     hp,
#     attack_power
# )

# Tuy nhiên cách này không được khuyến khích.


# Câu 3:
# Sau khi sửa lỗi kế thừa,
# chương trình sẽ tiếp tục lỗi tại:

# if w1 > w2:

# với lỗi:

# TypeError:
# '>' not supported between instances
# of 'Warrior' and 'Warrior'

# Vì Python không biết tiêu chí nào để so sánh
# hai đối tượng Warrior.


# Câu 4:
# Cần nạp chồng toán tử bằng Magic Method:

# def __gt__(self, other):

# Hàm nhận 2 tham số:
# self
# other

# để định nghĩa cách hoạt động của dấu >


# ==========================================
# PHẦN 2: SOURCE CODE ĐÃ SỬA
# ==========================================

class Character:
    """
    Lớp cha đại diện cho nhân vật cơ bản.
    """

    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    """
    Lớp Warrior kế thừa từ Character.
    """

    def __init__(
        self,
        name,
        hp,
        attack_power,
        bonus_armor
    ):
        # Gọi constructor của lớp cha
        super().__init__(
            name,
            hp,
            attack_power
        )

        self.bonus_armor = bonus_armor

    def get_total_power(self):
        """
        Tính tổng sức mạnh chiến đấu.
        """
        return (
            self.attack_power
            + self.bonus_armor
        )

    def __gt__(self, other):
        """
        Operator Overloading cho toán tử >
        So sánh theo tổng sức mạnh.
        """
        return (
            self.get_total_power()
            >
            other.get_total_power()
        )


# ==========================================
# KỊCH BẢN MATCHMAKING
# ==========================================

w1 = Warrior(
    "Arthur",
    1000,
    150,
    50
)

w2 = Warrior(
    "Lancelot",
    900,
    180,
    10
)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")


