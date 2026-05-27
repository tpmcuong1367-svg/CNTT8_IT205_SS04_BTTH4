lucky_num = 80

for i in range(1, 6):
    guess_num = int(input(f"Lượt {i} - Nhập số bạn đoán: "))

    if guess_num == lucky_num:
        print("Chúc mừng! Bạn đã đoán đúng số may mắn!")
        break

    if guess_num < lucky_num:
        print("Sai rồi, số may mắn lớn hơn số bạn đoán")
    else:
        print("Sai rồi, số may mắn nhỏ hơn số bạn đoán")

else:
    print("Bạn đã hết 5 lượt chơi. Chúc may mắn lần sau!")