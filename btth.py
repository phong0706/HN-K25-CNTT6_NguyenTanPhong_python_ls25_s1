"""
Class: BankAccount
1. Class Attributes:
- bank_name = "Vietcombank"
- transaction_fee = 2000
2. Instance Attributes:
- account_number
- _account_name
- __balance (private - name mangling)
3. Property:
- balance: chỉ cho phép đọc số dư, không có setter
- account_name: có getter và setter
  + Xóa khoảng trắng thừa
  + Chuyển thành chữ IN HOA
  + Không cho phép rỗng
4. Static Method:
- validate_account_number()
Vì chỉ dùng để kiểm tra dữ liệu đầu vào,
không cần truy cập class attribute hay instance attribute.
5. Class Method:
- update_transaction_fee()
Vì cần cập nhật transaction_fee dùng chung
cho toàn bộ đối tượng của lớp.
6. Instance Methods:
- deposit()
- withdraw()
- display_info()
Edge Cases:
- Số tiền <= 0
- Số dư không đủ
- Tên tài khoản rỗng
- Chưa tạo tài khoản nhưng thao tác chức năng 2-4
"""
class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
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
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = " ".join(new_name.split()).upper()
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee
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
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total
        return True
    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
def main():
    current_account = None
    while True:
        print("""===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================""")
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    account_number = input("Nhập số tài khoản 10 chữ số: ")
                    if BankAccount.validate_account_number(account_number):
                        break
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                while True:
                    account_name = input("Nhập tên chủ tài khoản: ").strip()
                    if account_name:
                        break
                    print("Tên tài khoản không được để trống")
                current_account = BankAccount(account_number, account_name)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")
            case "2":
                print("--- THÔNG TIN TÀI KHOẢN ---")
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()
            case "3":
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")

                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    while True:
                        print("1. Nạp tiền")
                        print("2. Rút tiền")
                        print("3. Quay lại")
                        transaction_choice = input("Nhập lựa chọn: ")
                        match transaction_choice:
                            case "1":
                                print("--- NẠP TIỀN ---")
                                try:
                                    amount = int(input("Nhập số tiền cần nạp: "))
                                    if current_account.deposit(amount):
                                        print(f"Nạp tiền thành công: +{amount:,} VND")
                                        print(f"Số dư mới: {current_account.balance:,} VND")
                                except ValueError:
                                    print("Số tiền không hợp lệ")
                            case "2":
                                print("--- RÚT TIỀN ---")
                                try:
                                    amount = int(input("Nhập số tiền cần rút: "))
                                    if current_account.withdraw(amount):
                                        print(f"Rút tiền thành công: -{amount:,} VND")
                                        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
                                    print(f"Số dư mới: {current_account.balance:,} VND")
                                except ValueError:
                                    print("Số tiền không hợp lệ")
                            case "3":
                                break
                            case _:
                                print("Lựa chọn không hợp lệ!")
            case "4":
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    print("--- Cập nhật Tên chủ tài khoản ---")
                    new_name = input("Nhập tên mới: ")
                    old_name = current_account.account_name
                    current_account.account_name = new_name
                    if old_name != current_account.account_name:
                        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
            case "5":
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: "))
                    if new_fee < 0:
                        print("Phí giao dịch không được âm")
                        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
                    else:
                        BankAccount.update_transaction_fee(new_fee)
                        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
                except ValueError:
                    print("Phí giao dịch không hợp lệ")
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn ko hợp lệ")
if __name__ == "__main__":
    main()