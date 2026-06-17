
class NetflixAccount:
    """
    @property:
        Dùng để đọc dữ liệu an toàn.

    @staticmethod:
        Hàm tiện ích, không dùng self hoặc cls.

    @classmethod:
        Hàm thao tác với thuộc tính của Class.
    """

    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    # -------------------------
    # Password Property
    # -------------------------
    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    # -------------------------
    # Plan Property (Read Only)
    # -------------------------
    @property
    def plan(self):
        return self.__plan

    # -------------------------
    # Static Method
    # -------------------------
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    # -------------------------
    # Class Method
    # -------------------------
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    # -------------------------
    # Add Profile
    # -------------------------
    def add_profile(self, profile_name):

        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công!")

    # -------------------------
    # Upgrade Plan
    # -------------------------
    def upgrade_plan(self, new_plan):

        plans = ["Basic", "Standard", "Premium"]

        if new_plan not in plans:
            print("Gói cước không hợp lệ!")
            return

        self.__plan = new_plan
        print("Nâng cấp gói cước thành công!")

    # -------------------------
    # Display Information
    # -------------------------
    def display_info(self):

        print("\n===== THÔNG TIN TÀI KHOẢN =====")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")

        if len(self.profiles) == 0:
            print("Profiles: Chưa có")
        else:
            print("Danh sách Profiles:")

            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")


# ==========================
# Main Program
# ==========================

current_account = None

while True:

    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")

    choice = input("Chọn chức năng (1-6): ")

    # -----------------------------
    # Register
    # -----------------------------
    if choice == "1":

        print("\n--- ĐĂNG KÝ TÀI KHOẢN ---")

        email = input("Nhập Email: ")

        if not NetflixAccount.validate_email(email):
            print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
            continue

        current_account = NetflixAccount(email)

        while True:

            password = input("Nhập mật khẩu: ")

            try:
                current_account.password = password
                break

            except ValueError as e:
                print(e)

        print("Đăng ký tài khoản thành công!")

    # -----------------------------
    # View Account
    # -----------------------------
    elif choice == "2":

        if current_account is None:

            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        current_account.display_info()

    # -----------------------------
    # Add Profile
    # -----------------------------
    elif choice == "3":

        if current_account is None:

            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        profile_name = input("Nhập tên Profile: ")

        current_account.add_profile(profile_name)

    # -----------------------------
    # Upgrade Plan
    # -----------------------------
    elif choice == "4":

        if current_account is None:

            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        print("\nCác gói hiện có:")
        print("1. Basic")
        print("2. Standard")
        print("3. Premium")

        new_plan = input("Nhập tên gói muốn nâng cấp: ")

        current_account.upgrade_plan(new_plan)

    # -----------------------------
    # Update Policy
    # -----------------------------
    elif choice == "5":

        try:

            new_limit = int(
                input("Nhập số lượng Profile tối đa mới: ")
            )

            if new_limit <= 0:
                print("Giới hạn phải lớn hơn 0")
                continue

            NetflixAccount.update_max_profiles(new_limit)

            print(
                f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}"
            )

        except ValueError:

            print("Dữ liệu không hợp lệ!")

    # -----------------------------
    # Exit
    # -----------------------------
    elif choice == "6":

        print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
        break

    else:

        print("Lựa chọn không hợp lệ!")

