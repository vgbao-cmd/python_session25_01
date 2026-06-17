class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    @property
    def account_name(self):
        return self._account_name
    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = new_name.strip().upper()
        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned_name
    @staticmethod
    def validate_account_number(account_number) :
        return account_number.isdigit() and len(account_number) == 10
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return False
        cls.transaction_fee = new_fee
        return True
    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True
    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại")
            return False
        self.__balance -= total_deduction
        return True
    def display_info(self) -> None:
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
def run_banking_simulator():
    current_account = None 
    while True:
        print("VIETCOMBANK DIGIBANK SIMULATOR")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print("MỞ TÀI KHOẢN MỚI")
            while True:
                account_number_input = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(account_number_input):
                    break
                print("Số tài khoản không hợp lệ")
            account_name_input = input("Nhập tên chủ tài khoản: ").strip()
            while not account_name_input.strip():
                print("Tên tài khoản không được để trống")
                account_name_input = input("Nhập tên chủ tài khoản: ").strip()
            current_account = BankAccount(account_number_input, account_name_input)
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Tên chủ tài khoản: {current_account.account_name}")
        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("\nHệ thống chưa có thông tin tài khoản")
                continue
            if choice == "2":
                print("THÔNG TIN TÀI KHOẢN")
                current_account.display_info()
            elif choice == "3":
                print("GIAO DỊCH NẠP / RÚT TIỀN")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                type_choice = input("Chọn loại giao dịch (1-2): ").strip()
                if type_choice not in ["1", "2"]:
                    print("Lựa chọn loại giao dịch không hợp lệ")
                    continue
                try:
                    amount_input = float(input("Nhập số tiền giao dịch: ").strip())
                except ValueError:
                    print("Vui lòng nhập số tiền hợp lệ bằng ký số")
                    continue
                if type_choice == "1":
                    if current_account.deposit(amount_input):
                        print(f"Nạp tiền thành công: +{amount_input:,} VND")
                else:
                    if current_account.withdraw(amount_input):
                        print(f"Rút tiền thành công: -{amount_input:,} VND")
                        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
                print(f"Số dư mới: {current_account.balance:,} VND")
            elif choice == "4":
                print("CẬP NHẬT TÊN CHỦ TÀI KHOẢN")
                new_name_input = input("Nhập tên mới: ")               
                old_name = current_account.account_name
                current_account.account_name = new_name_input
                if current_account.account_name != old_name or new_name_input.strip().upper() == old_name:
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
        elif choice == "5":
            print("ĐỔI PHÍ GIAO DỊCH HỆ THỐNG")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee_input = int(input("Nhập phí giao dịch mới: ").strip())
                if BankAccount.update_transaction_fee(new_fee_input):
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
            except ValueError:
                print("Phí giao dịch phải là một số nguyên")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6")
if __name__ == "__main__":
    run_banking_simulator()