class BankAccount:
    # Class attributes
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        # Private attributes
        self.__account_number = account_number
        self.__account_name = None
        self.account_name = account_name  # dùng setter để chuẩn hóa tên
        self.__balance = 0

    # Property chỉ đọc số dư
    @property
    def balance(self):
        return self.__balance

    # Property cho tên tài khoản
    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = new_name.strip().upper()

    # Static method kiểm tra số tài khoản
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Class method đổi phí giao dịch
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    # Instance methods
    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.__balance:,} VND")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


# ================== CLI Menu ==================
def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ")
                if BankAccount.validate_account_number(acc_num):
                    acc_name = input("Nhập tên chủ tài khoản: ")
                    current_account = BankAccount(acc_num, acc_name)
                    print("Mở tài khoản thành công!")
                    current_account.display_info()
                    break
                else:
                    print("Số tài khoản không hợp lệ! Số tài khoản phải gồm đúng 10 chữ số.")

        elif choice == "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản.")
            else:
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                trans_choice = input("Chọn loại giao dịch (1-2): ")
                try:
                    amount = int(input("Nhập số tiền giao dịch: "))
                except ValueError:
                    print("Số tiền giao dịch phải là số nguyên dương")
                    continue

                if trans_choice == "1":
                    current_account.deposit(amount)
                elif trans_choice == "2":
                    current_account.withdraw(amount)
                else:
                    print("Lựa chọn không hợp lệ")

        elif choice == "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản.")
            else:
                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name
                if new_name.strip():
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Phí giao dịch phải là số nguyên")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-6.")


if __name__ == "__main__":
    main()
