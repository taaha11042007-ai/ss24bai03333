class MemberCard:

    # Class Attribute
    point_value_vnd = 1000


    def __init__(self, card_id, name, points=0):

        self.card_id = card_id
        self.name = name

        # private
        self.__points = points
        self.__tier = "Standard"



    # Getter điểm
    @property
    def points(self):
        return self.__points


    # Getter hạng
    @property
    def tier(self):
        return self.__tier



    # Static kiểm tra mã thẻ
    @staticmethod
    def is_valid_card_id(card_id):

        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        if not card_id[2:].isdigit():
            return False

        return True



    # Tích điểm
    def earn_points(self, bill_amount):

        point = bill_amount // 10000

        self.__points += point


        print(
            f"\nKhách hàng: {self.name}"
        )

        print(
            f"Hóa đơn: {bill_amount:,} VNĐ"
        )

        print(
            f"Số điểm được tích: {point}"
        )

        print(
            f"Tổng điểm hiện tại: {self.__points}"
        )


        if self.__points >= 100 and self.__tier != "VIP":

            self.__tier = "VIP"

            print(
                "Chúc mừng! Khách hàng đã được nâng hạng lên VIP."
            )


        print(
            f"Hạng thẻ hiện tại: {self.__tier}"
        )



    # Đổi điểm
    def redeem_points(self, points_to_use):

        if (
            points_to_use <= 0
            or points_to_use > self.__points
        ):

            print(
                "\nKhông thể đổi điểm!"
            )

            print(
                "Số điểm muốn sử dụng vượt quá số điểm hiện có."
            )

            print(
                f"Điểm hiện tại của khách: {self.__points}"
            )

            return



        self.__points -= points_to_use


        discount = (
            points_to_use *
            MemberCard.point_value_vnd
        )


        print(
            f"\nĐã trừ {points_to_use} điểm."
        )

        print(
            f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!"
        )

        print(
            f"Số điểm còn lại: {self.__points}"
        )

        print(
            f"Hạng thẻ hiện tại: {self.__tier}"
        )



    # Class Method cập nhật tỷ giá
    @classmethod
    def update_point_value(cls, new_value):

        cls.point_value_vnd = new_value

        print(
            "Cập nhật tỷ giá thành công!"
        )

        print(
            f"Tỷ giá mới: 1 điểm = {cls.point_value_vnd:,} VNĐ"
        )