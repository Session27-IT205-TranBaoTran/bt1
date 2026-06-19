from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"
    
    def __init__(self, account_number, account_name, balance=0.0):
        if type(self) == BaseAccount:
            raise TypeError("Cannot instantiate abstract class BaseAccount")
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = float(balance)
        
    @property
    def account_name(self):
        return self._account_name
        
    @account_name.setter
    def account_name(self, val):
        self._account_name = " ".join(val.split()).upper()
        
    @property
    def balance(self):
        return self.__balance
        
    def _change_balance(self, amount):
        self.__balance += float(amount)
        
    @abstractmethod
    def deposit(self, amount):
        pass
        
    @abstractmethod
    def withdraw(self, amount):
        pass
        
    def __add__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance + other.balance
        return NotImplemented
        
    def __lt__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance < other.balance
        return NotImplemented
        
    @staticmethod
    def validate_account_number(account_number):
        return len(account_number) == 10 and account_number.isdigit()
        
    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name

class SavingsAccount(BaseAccount):
    def __init__(self, account_number, account_name, interest_rate, balance=0.0):
        super().__init__(account_number, account_name, balance)
        self.interest_rate = float(interest_rate)
        
    def deposit(self, amount):
        self._change_balance(amount)
        
    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee
        if self.balance >= total:
            self._change_balance(-total)
            return fee
        else:
            raise ValueError("Không đủ số dư để thực hiện giao dịch")
            
    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._change_balance(interest)
        return interest

class CreditAccount(BaseAccount):
    def __init__(self, account_number, account_name, credit_limit, balance=0.0):
        super().__init__(account_number, account_name, balance)
        self.credit_limit = float(credit_limit)
        
    def deposit(self, amount):
        self._change_balance(amount)
        
    def withdraw(self, amount):
        if self.balance - amount >= -self.credit_limit:
            self._change_balance(-amount)
        else:
            raise ValueError("Vượt quá hạn mức thấu chi cho phép")

class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            return amount * 0.01
        return 0.0

class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def __init__(self, account_number, account_name, interest_rate, balance=0.0):
        super().__init__(account_number, account_name, interest_rate, balance)
        
    def deposit(self, amount):
        super().deposit(amount)
        bonus = self.cashback_reward(amount)
        if bonus > 0:
            self._change_balance(bonus)
            return bonus
        return 0.0

class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)

def process_payment(payment_gateway, account, amount):
    if not hasattr(payment_gateway, "execute_pay"):
        raise AttributeError("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp")
    payment_gateway.execute_pay(account, amount)

def main():
    accounts = []
    current_account = None
    
    while True:
        print("\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
        print("1. Mở tài khoản mới (Chọn loại tài khoản)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-7): ")
        
        if choice == "1":
            print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
            print("1. Savings Account (Tài khoản Tiết kiệm)")
            print("2. Credit Account (Tài khoản Tín dụng)")
            print("3. Hybrid Account (Tài khoản Đa năng)")
            type_choice = input("Chọn loại tài khoản (1-3): ")
            
            acc_num = input("Nhập số tài khoản 10 chữ số: ")
            if not BaseAccount.validate_account_number(acc_num):
                print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                continue
                
            name = input("Nhập tên chủ tài khoản: ")
            
            if type_choice == "1":
                rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
                current_account = SavingsAccount(acc_num, name, rate)
                accounts.append(current_account)
                print(f"\nMở tài khoản Tiết kiệm thành công!\nChủ tài khoản: {current_account.account_name}")
            elif type_choice == "2":
                limit = float(input("Nhập hạn mức tín dụng: "))
                current_account = CreditAccount(acc_num, name, limit)
                accounts.append(current_account)
                print(f"\nMở tài khoản Tín dụng thành công!\nChủ tài khoản: {current_account.account_name}")
            elif type_choice == "3":
                rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
                current_account = HybridAccount(acc_num, name, rate)
                accounts.append(current_account)
                print(f"\nMở tài khoản Đa năng Hybrid thành công!\nChủ tài khoản: {current_account.account_name}")
                
        elif choice == "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
            print(f"Loại tài khoản: {type(current_account).__name__}")
            print(f"Ngân hàng: {current_account.bank_name}")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Chủ tài khoản: {current_account.account_name}")
            print(f"Số dư: {current_account.balance:,.0f} VND")
            if hasattr(current_account, "interest_rate"):
                print(f"Lãi suất: {current_account.interest_rate * 100}% / năm")
            if hasattr(current_account, "credit_limit"):
                print(f"Hạn mức tín dụng: {current_account.credit_limit:,.0f} VND")
            print(f"Thứ tự kế thừa (MRO): {[cls.__name__ for cls in type(current_account).__mro__]}")
            
        elif choice == "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            tx_choice = input("Chọn giao dịch (1-2): ")
            
            if tx_choice == "1":
                amount = float(input("Nhập số tiền nạp: "))
                res = current_account.deposit(amount)
                print("Nạp tiền thành công!")
                if isinstance(current_account, HybridAccount) and res and res > 0:
                    print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({res:,.0f} VND) vào tài khoản!")
                print(f"Số dư mới: {current_account.balance:,.0f} VND")
            elif tx_choice == "2":
                amount = float(input("Nhập số tiền cần rút: "))
                try:
                    res = current_account.withdraw(amount)
                    print("Rút tiền thành công!")
                    print(f"Số tiền rút: {amount:,.0f} VND")
                    if isinstance(current_account, SavingsAccount) and not isinstance(current_account, HybridAccount):
                        print(f"Phí phạt rút trước hạn (2%): {res:,.0f} VND")
                    print(f"Số dư còn lại: {current_account.balance:,.0f} VND")
                except ValueError as e:
                    print(e)
                    
        elif choice == "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            if isinstance(current_account, SavingsAccount):
                print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
                print(f"Số dư trước tính lãi: {current_account.balance:,.0f} VND")
                print(f"Lãi suất năm: {current_account.interest_rate * 100}%")
                interest = current_account.apply_interest()
                print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
                print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")
            else:
                print("Tính năng không hỗ trợ cho loại tài khoản này.")
                
        elif choice == "5":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
            print(f"Tài khoản hiện tại (A): {current_account.account_name} (Số dư: {current_account.balance:,.0f} VND)")
            
            other_accs = [a for a in accounts if a.account_number != current_account.account_number]
            if not other_accs:
                print("Hệ thống không có tài khoản đối ứng khác để so sánh.")
                continue
                
            print("Danh sách tài khoản khả dụng:")
            for idx, acc in enumerate(other_accs):
                print(f"{idx}. {acc.account_number} ({acc.account_name} - Số dư: {acc.balance:,.0f} VND)")
                
            other_idx = int(input("Chọn tài khoản đối ứng (B) từ danh sách hệ thống: "))
            other_account = other_accs[other_idx]
            
            is_lt = current_account < other_account
            if is_lt == NotImplemented:
                print("Lỗi kiểu dữ liệu khi thực hiện so sánh.")
            else:
                comp_str = "NHỎ HƠN" if is_lt else "LỚN HƠN HOẶC BẰNG"
                print(f"[Kết quả So sánh (__lt__)]: Số dư tài khoản A {comp_str} số dư tài khoản B.")
                
            total_sum = current_account + other_account
            if total_sum == NotImplemented:
                print("Lỗi kiểu dữ liệu khi thực hiện cộng gộp.")
            else:
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_sum:,.0f} VND")
                
        elif choice == "6":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
            print("1. Thanh toán qua VNPay")
            print("2. Thanh toán qua Viettel Money")
            gw_choice = input("Chọn cổng thanh toán (1-2): ")
            amount = float(input("Nhập số tiền hóa đơn: "))
            
            gateway = VNPayGateway() if gw_choice == "1" else ViettelMoneyGateway()
            
            try:
                process_payment(gateway, current_account, amount)
                print("Xác thực thanh toán bằng Duck Typing thành công!")
                print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
                print(f"Số dư mới: {current_account.balance:,.0f} VND.")
            except (ValueError, AttributeError) as e:
                print(e)
                
        elif choice == "7":
            print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
            break

if __name__ == "__main__":
    main()