import logging
import os


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Lỗi khi số tiền không hợp lệ."""
    pass


class InsufficientBalanceError(Exception):
    """Lỗi khi số dư không đủ."""
    pass


class Wallet:
    """Quản lý ví MoMo."""

    def __init__(self):
        """Khởi tạo số dư."""
        self.balance = 0

    def deposit(self, amount):
        """Nạp tiền vào ví."""
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """Chuyển tiền."""

        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND to {phone}. "
            f"Current Balance: {self.balance}"
        )

    def get_balance(self):
        """Lấy số dư."""
        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )
        return self.balance


def display_menu():
    """Hiển thị menu."""

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")


def deposit_money(wallet):
    """Xử lý nạp tiền."""

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{amount:,} VND"
            )
            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )
            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error(
                "ValueError: Invalid numeric input "
                "for deposit."
            )

        except InvalidAmountError:
            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )
            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process "
                f"{amount} VND."
            )


def transfer_money(wallet):
    """Xử lý chuyển tiền."""

    print("\n--- CHUYỂN TIỀN ---")

    try:
        phone = input(
            "Nhập số điện thoại người nhận: "
        )

        if not phone.isdigit() or len(phone) != 10:
            print(
                "Lỗi: Số điện thoại phải "
                "gồm 10 chữ số."
            )
            return

        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )
        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )
        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )
        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process "
            f"{amount} VND."
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )
        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer "
            f"{amount} VND with balance "
            f"{wallet.balance} VND."
        )


def show_logs():
    """Hiển thị 5 log gần nhất."""

    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT "
        "TRONG HỆ THỐNG ---"
    )

    if not os.path.exists(
        "momo_transactions.log"
    ):
        print(
            "Chưa có lịch sử giao dịch "
            "nào trong hệ thống."
        )
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        lines = file.readlines()

    if not lines:
        print(
            "Chưa có lịch sử giao dịch "
            "nào trong hệ thống."
        )
        return

    for index, line in enumerate(
        lines[-5:],
        start=1
    ):
        print(f"{index}. {line.strip()}")


def show_balance(wallet):
    """Hiển thị số dư."""

    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.get_balance()

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )


def main():
    """Hàm chính."""

    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            show_logs()

        elif choice == "4":
            show_balance(wallet)

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "dịch vụ."
            )

            logging.info("System shutdown")
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()