from member_card import MemberCard



cards = [

    MemberCard(
        "RC01",
        "Nguyen Van A",
        150
    ),

    MemberCard(
        "RC02",
        "Tran Thi B",
        20
    )
]



def find_card(card_id):

    for card in cards:

        if card.card_id == card_id:
            return card

    return None





def main():

    while True:

        print("""
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====

1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm
6. Thoát chương trình

================================================
""")


        try:

            choice = int(
                input("Chọn chức năng (1-6): ")
            )



            # Xem danh sách
            if choice == 1:


                for index, card in enumerate(cards,1):

                    print(
                        f"{index}. "
                        f"Mã: {card.card_id} | "
                        f"Tên: {card.name} | "
                        f"Điểm: {card.points} | "
                        f"Hạng: {card.tier}"
                    )



            # Đăng ký
            elif choice == 2:


                print(
                    "\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---"
                )


                card_id = input(
                    "Nhập mã thẻ: "
                )


                if not MemberCard.is_valid_card_id(card_id):

                    print(
                        "Mã thẻ không hợp lệ!"
                    )
                    continue



                if find_card(card_id):

                    print(
                        "Mã thẻ đã tồn tại trong hệ thống!"
                    )

                    continue



                name = input(
                    "Nhập tên khách hàng: "
                )


                name = name.title()



                new_card = MemberCard(
                    card_id,
                    name
                )


                cards.append(new_card)


                print(
                    "Đăng ký thẻ thành viên thành công!"
                )



            # Tích điểm
            elif choice == 3:


                print(
                    "\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---"
                )


                card = find_card(
                    input("Nhập mã thẻ: ")
                )


                if card:

                    money = int(
                        input("Nhập tổng tiền hóa đơn: ")
                    )

                    card.earn_points(money)


                else:
                    print("Không tìm thấy thẻ!")



            # Đổi điểm
            elif choice == 4:


                print(
                    "\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---"
                )


                card = find_card(
                    input("Nhập mã thẻ: ")
                )


                if card:

                    point = int(
                        input("Nhập số điểm muốn sử dụng: ")
                    )

                    card.redeem_points(point)


                else:
                    print("Không tìm thấy thẻ!")



            # Đổi tỷ giá
            elif choice == 5:


                print(
                    f"Tỷ giá hiện tại: "
                    f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
                )


                new_value = int(
                    input("Nhập tỷ giá mới cho 1 điểm: ")
                )


                MemberCard.update_point_value(
                    new_value
                )



            elif choice == 6:

                print(
                    "Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!"
                )

                break



            else:

                print(
                    "Vui lòng chọn từ 1-6"
                )



        except ValueError:

            print(
                "Dữ liệu nhập không hợp lệ!"
            )




if __name__ == "__main__":
    main()