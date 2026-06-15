import logging
import re


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Wallet management class."""

    def __init__(self):
        """Initialize wallet."""
        self.balance = 0

    def deposit(self, amount):
        """
        Deposit money.

        Args:
            amount (int)

        Returns:
            int
        """
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """
        Transfer money.

        Args:
            phone (str)
            amount (int)

        Returns:
            int
        """
        if amount <= 0:
            raise InvalidAmountError

        if self.balance < amount:
            raise InsufficientBalanceError

        if amount >= 10_000_000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone}. Current Balance: {self.balance}"
        )


def display_menu():
    """Display menu."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=====================================")


def format_money(amount):
    """
    Format currency.

    Args:
        amount (int)

    Returns:
        str
    """
    return f"{amount:,}"


def input_amount():
    """
    Input amount.

    Returns:
        int
    """
    while True:
        try:
            return int(input("Nhập số tiền: "))
        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error(
                "ValueError: Invalid numeric input."
            )


def handle_deposit(wallet):
    """
    Handle deposit.

    Args:
        wallet (Wallet)
    """
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = input_amount()

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{format_money(amount)} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{format_money(wallet.balance)} VND"
            )

            break

        except InvalidAmountError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )


def handle_transfer(wallet):
    """
    Handle transfer.

    Args:
        wallet (Wallet)
    """
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not re.fullmatch(r"\d{10}", phone):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới số điện thoại "
            f"{phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{format_money(amount)} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{format_money(wallet.balance)} VND"
        )

    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{format_money(wallet.balance)} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )


def show_balance(wallet):
    """
    Show balance.

    Args:
        wallet (Wallet)
    """
    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{format_money(wallet.balance)} VND"
    )

    logging.info(
        f"Balance checked. "
        f"Current Balance: {wallet.balance}"
    )


def main():
    """Main function."""
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        match choice:
            case "1":
                handle_deposit(wallet)

            case "2":
                handle_transfer(wallet)

            case "3":
                show_balance(wallet)

            case "4":
                logging.info("System shutdown")

                print(
                    "\nCảm ơn bạn đã sử dụng dịch vụ."
                )

                break

            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()