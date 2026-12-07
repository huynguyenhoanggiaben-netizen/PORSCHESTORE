# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
import os
import json
import tkinter as tk

from tkinter import ttk, messagebox
from PIL import Image, ImageTk, ImageOps


class ToolTip:
    def __init__(self, widget, text, delay=500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tip = None
        self._job = None
        # add="+" so this never replaces bindings the widget already has.
        widget.bind("<Enter>", self._schedule, add="+")
        widget.bind("<Leave>", self._hide, add="+")
        widget.bind("<ButtonPress>", self._hide, add="+")

    def _schedule(self, _event=None):
        self._cancel()
        self._job = self.widget.after(self.delay, self._show)

    def _cancel(self):
        if self._job is not None:
            self.widget.after_cancel(self._job)
            self._job = None

    def _show(self):
        if self.tip is not None:
            return
        x = self.widget.winfo_rootx() + 12
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 6
        self.tip = tk.Toplevel(self.widget)
        # No title bar or border — it should look like a tooltip, not a window.
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{x}+{y}")
        tk.Label(
            self.tip,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            padx=6,
            pady=3,
        ).pack()

    def _hide(self, _event=None):
        self._cancel()
        if self.tip is not None:
            self.tip.destroy()
            self.tip = None

THEME_BG = "#081b1a"
THEME_FG = "#1a1a1a"
THEME_ACCENT = "#2a7de1"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)


def apply_theme(root):
    """Apply the project theme as defaults; per-widget options override these."""
    root.configure(bg=THEME_BG)
    root.option_add("*background", THEME_BG)
    root.option_add("*foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)
    root.option_add("*Entry.background", THEME_FIELD_BG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Button.background", THEME_ACCENT)
    root.option_add("*Button.foreground", THEME_ACCENT_FG)
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure(".", background=THEME_BG, foreground=THEME_FG, fieldbackground=THEME_FIELD_BG, font=THEME_FONT)


class LoginPage:
    def __init__(self, root):
        self.root = root
        root.title("LoginPage")
        root.geometry("600x400")
        root.update_idletasks()
        root.geometry(
            f"+{(root.winfo_screenwidth() - 600) // 2}"
            f"+{(root.winfo_screenheight() - 400) // 2}"
        )
        apply_theme(root)

        # Kept on self, or Python garbage-collects it and the image goes blank.
        self.image1_image = ImageTk.PhotoImage(Image.open("images.jpg").resize((290, 380)))
        self.image1 = tk.Label(root, image=self.image1_image)
        self.image1.place(x=10, y=10, width=290, height=380)

        self.label1 = tk.Label(root, text="Login", fg="#ffffff", font=("Helvetica", 18, "bold"))
        self.label1.place(x=310, y=20, width=280, height=40)

        self.label2 = tk.Label(root, text="Email", fg="#ffffff", font=("Helvetica", 11))
        self.label2.place(x=320, y=70, width=50, height=30)

        self.email_input = tk.Entry(root, font=("Helvetica", 11))
        self.email_input.place(x=320, y=110, width=260, height=30)

        self.nav_home = tk.Label(root, text="Password", fg="#ffffff", font=("Helvetica", 11))
        self.nav_home.place(x=320, y=170, width=80, height=30)

        self.password_input = tk.Entry(root, show="*", font=("Helvetica", 11))
        self.password_input.place(x=320, y=210, width=260, height=30)

        self.login_btn = tk.Button(root, text="Login now", command=self.on_login_btn, bg="#22a584", font=("Helvetica", 11))
        self.login_btn.place(x=320, y=290, width=260, height=40)

        self.register_btn = tk.Button(root, text="Create an account", command=self.on_register_btn, bg="#466d61")
        self.register_btn.place(x=320, y=350, width=260, height=30)

        # Tạo đăng ký ở đây
        self.register_page = RegisterPage(self.root) # Tạo ra màn đăng ký
        self.register_page.root.withdraw() # ẩn màn đăng ký đi

        # Tạo homepage ở đây
        self.home_page = HomePage(self.root) # Tạo ra màn home
        self.home_page.root.withdraw() # ẩn màn home đi


    def on_login_btn(self):
        email = self.email_input.get().strip()
        password = self.password_input.get()

        if not email or not password:
            messagebox.showwarning('Cảnh báo', 'Ko được để trống')
            return
        
        with open('porsche-store/data/users.json', 'r') as file:
            user_data = json.load(file)
            for item in user_data:
                if item['email'] == email and item['password'] == password:
                    messagebox.showinfo('Thông báo', 'Đăng nhập thành công')

                    self.root.withdraw() # Ẩn màn hiện tại đi
                    self.home_page.root.deiconify() # hiện màn home lên

                    return
            messagebox.showerror('Thông báo', 'Tài khoản không chính xác')

    def on_register_btn(self):
        self.root.withdraw() # Ẩn màn hiện tại đi
        self.register_page.root.deiconify() # hiện màn đăng ký lên
class RegisterPage:
    def __init__(self, master):
        self.master = master
        root = tk.Toplevel(master)
        self.root = root
        root.title("RegisterPage")
        root.geometry("600x400")
        root.update_idletasks()
        root.geometry(
            f"+{(root.winfo_screenwidth() - 600) // 2}"
            f"+{(root.winfo_screenheight() - 400) // 2}"
        )
        apply_theme(root)

        # Kept on self, or Python garbage-collects it and the image goes blank.
        self.image1_image = ImageTk.PhotoImage(Image.open("images.jpg").resize((290, 380)))
        self.image1 = tk.Label(root, image=self.image1_image)
        self.image1.place(x=300, y=10, width=290, height=380)

        self.label1 = tk.Label(root, text="Sign up", fg="#ffffff", font=("Helvetica", 18, "bold"))
        self.label1.place(x=10, y=20, width=280, height=40)

        self.label2 = tk.Label(root, text="Email", fg="#ffffff", font=("Helvetica", 11))
        self.label2.place(x=10, y=60, width=50, height=30)

        self.email_input = tk.Entry(root, font=("Helvetica", 11))
        self.email_input.place(x=20, y=100, width=260, height=30)

        self.nav_home = tk.Label(root, text="Password", fg="#ffffff", font=("Helvetica", 11))
        self.nav_home.place(x=10, y=140, width=80, height=30)

        self.password_input = tk.Entry(root, show="*", font=("Helvetica", 11))
        self.password_input.place(x=20, y=180, width=260, height=30)

        self.wishlist_nav = tk.Label(root, text="Confirm password", fg="#ffffff", font=("Helvetica", 11))
        self.wishlist_nav.place(x=10, y=220, width=140, height=30)

        self.cf_password_input = tk.Entry(root, show="*", font=("Helvetica", 11))
        self.cf_password_input.place(x=20, y=260, width=260, height=30)

        self.register_btn = tk.Button(root, text="Register now", command=self.on_register_btn, bg="#317b7c")
        self.register_btn.place(x=20, y=310, width=260, height=30)

        self.login_btn = tk.Button(root, text="Login to your account", command=self.on_login_btn, bg="#1d4344")
        self.login_btn.place(x=20, y=350, width=260, height=30)

    def on_register_btn(self):
        # 1. Kiểm tra thông tin đăng ký
        email = self.email_input.get().strip() # strip để bỏ đi khoảng trống 2 đầu
        password = self.password_input.get()
        cf_password = self.cf_password_input.get()
        # Kiểm tra để trống
        if not email or not password or not cf_password:
            messagebox.showwarning('Thông báo', 'Vui lòng nhập đầy đủ thông tin')
            return # dừng lại
        if '@' not in email or '.' not in email:
            messagebox.showerror('Lỗi', 'Email không hợp lệ')
            return
        if len(password) < 6:
            messagebox.showerror('Lỗi', 'Mật khẩu phải có ít nhất 6 ký tự')
            return
        if password != cf_password:
            messagebox.showerror('Lỗi', 'Mật khẩu không khớp')
            return

        # 2. Lưu lại tài khoản vào file users.json
        new_account = {
            'email': email,
            'password': password
        }
        # Lấy danh sách dữ liệu tài khoản
        with open('porsche-store/data/users.json', 'r') as file:
            users_data = json.load(file) # lấy danh sách TK

            for item in users_data:
                if item['email'] == email:
                    messagebox.showerror('Lỗi', 'Email đã được sử dụng')
                    return

            users_data.append(new_account) # Thêm TK mới vào danh sách
        # Lưu lại danh sách mới vào file json
        with open('porsche-store/data/users.json', 'w') as file:
            json.dump(users_data, file)
            messagebox.showinfo('Thông báo', 'Đăng ký tài khoản thành công')

    def on_login_btn(self):
        self.root.withdraw()
        self.master.deiconify()


class HomePage:
    def __init__(self, master):
        root = tk.Toplevel(master)
        self.root = root
        root.title("HomePage")
        root.geometry("1280x720")
        root.resizable(False, False)

        apply_theme(root)
        self.car_images = []
        # DỮ LIỆU XE

        self.cars = []
        with open('porsche-store\\data\\cars.json', 'r') as file:
            self.cars = json.load(file)

        # HEADER
        self.header_frame = tk.Frame(
            root,
            relief="groove",
            bd=2
        )
        self.header_frame.place(
            x=0, y=0,
            width=1280,
            height=70
        )

        self.label2 = tk.Label(
            self.header_frame,
            text="PORSCHE STORE",
            fg="#ffffff",
            font=("Helvetica", 20, "bold")
        )
        self.label2.place(
            x=20, y=20,
            width=250,
            height=30
        )

        self.logout_btn = tk.Button(
            self.header_frame,
            text="Log out",
            command=self.on_logout_btn,
            bg="#2e871c"
        )
        self.logout_btn.place(
            x=1150, y=15,
            width=100,
            height=40
        )

        self.label3 = tk.Label(
            self.header_frame,
            text="Home",
            fg="#0c0d0d",
            bg="#6cea85",
            font=("Helvetica", 12)
        )
        self.label3.place(
            x=290, y=22,
            width=90,
            height=26
        )

        self.label4 = tk.Label(
            self.header_frame,
            text="Wishlist",
            fg="#ffffff",
            bg="#071b1a",
            font=("Helvetica", 12)
        )
        self.label4.place(
            x=390, y=24,
            width=90,
            height=26
        )

        # MAIN FRAME
        self.main_frame = tk.Frame(
            root,
            relief="groove",
            bd=2
        )
        self.main_frame.place(
            x=0, y=70,
            width=1280,
            height=650
        )

        # Tiêu đề
        self.label5 = tk.Label(
            self.main_frame,
            text="CAR LIST",
            fg="#ffffff",
            font=("Helvetica", 20, "bold")
        )
        self.label5.place(
            x=20, y=25,
            width=140,
            height=35
        )

        # Ô tìm kiếm
        self.search_input = tk.Entry(
            self.main_frame,
            font=("Helvetica", 13)
        )
        self.search_input.place(
            x=200, y=22,
            width=370,
            height=40
        )

        ToolTip(
            self.search_input,
            "Tìm kiếm theo tên, dòng xe, năm, màu hoặc giá"
        )

        # Nhấn Enter để tìm kiếm
        self.search_input.bind(
            "<Return>",
            self.on_search_btn
        )

        # Nút tìm kiếm
        self.search_btn = tk.Button(
            self.main_frame,
            text="Tìm kiếm",
            command=self.on_search_btn,
            font=("Helvetica", 12)
        )
        self.search_btn.place(
            x=590, y=22,
            width=110,
            height=40
        )

        # SCROLL AREA

        # Canvas: vùng có thể cuộn
        self.grid_canvas = tk.Canvas(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#828282"
        )
        self.grid_canvas.place(
            x=20, y=80,
            width=1190,
            height=550
        )

        # Scrollbar
        self.scrollbar1 = tk.Scrollbar(
            self.main_frame,
            orient="vertical",
            command=self.grid_canvas.yview
        )
        self.scrollbar1.place(
            x=1210, y=80,
            width=20,
            height=550
        )

        # Kết nối Scrollbar với Canvas
        self.grid_canvas.configure(
            yscrollcommand=self.scrollbar1.set
        )

        # Frame chứa danh sách xe
        self.grid_frame = tk.Frame(
            self.grid_canvas,
            bg="white"
        )

        # Đặt Frame vào bên trong Canvas
        self.canvas_window = self.grid_canvas.create_window(
            (0, 0),
            window=self.grid_frame,
            anchor="nw"
        )

        # Cập nhật vùng cuộn khi Frame thay đổi kích thước
        self.grid_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        # Điều chỉnh chiều rộng Frame theo Canvas
        self.grid_canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        # Bắt sự kiện cuộn chuột trên cửa sổ
        self.root.bind(
            "<MouseWheel>",
            self.on_mousewheel
        )

        # Hỗ trợ Linux
        self.root.bind(
            "<Button-4>",
            self.on_mousewheel_linux
        )
        self.root.bind(
            "<Button-5>",
            self.on_mousewheel_linux
        )

        # Hiển thị danh sách xe ban đầu
        self.render_cars(self.cars)

    # CẬP NHẬT VÙNG CUỘN
    def update_scroll_region(self, event=None):
        self.grid_canvas.configure(
            scrollregion=self.grid_canvas.bbox("all")
        )

    def update_canvas_width(self, event):
        self.grid_canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    # CUỘN BẰNG CHUỘT
    def on_mousewheel(self, event):
        # Chỉ cuộn khi con trỏ đang nằm trong vùng danh sách
        x = self.root.winfo_pointerx()
        y = self.root.winfo_pointery()

        canvas_x = self.grid_canvas.winfo_rootx()
        canvas_y = self.grid_canvas.winfo_rooty()

        canvas_width = self.grid_canvas.winfo_width()
        canvas_height = self.grid_canvas.winfo_height()

        inside_canvas = (
            canvas_x <= x <= canvas_x + canvas_width
            and canvas_y <= y <= canvas_y + canvas_height
        )

        if inside_canvas:
            self.grid_canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

    def on_mousewheel_linux(self, event):
        if event.num == 4:
            self.grid_canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.grid_canvas.yview_scroll(1, "units")

    def load_image(self, image_path, size=(290, 180)):
        image = Image.open(image_path)
        image = image.resize(size)

        photo = ImageTk.PhotoImage(image)

        # Giữ tham chiếu ảnh
        self.car_images.append(photo)

        return photo
    # RENDER DANH SÁCH XE
    def render_cars(self, cars):

        # Xóa danh sách cũ
        for widget in self.grid_frame.winfo_children():
            widget.destroy()

        # Không tìm thấy xe
        if not cars:
            empty_label = tk.Label(
                self.grid_frame,
                text="Không tìm thấy xe phù hợp!",
                font=("Helvetica", 16, "bold"),
                fg="#888888",
                bg="white"
            )
            empty_label.pack(
                fill="both",
                expand=True,
                pady=100
            )

            self.update_scroll_region()
            self.grid_canvas.yview_moveto(0)
            return

        # Mỗi hàng có 3 card
        for i, car in enumerate(cars):

            row = i // 3
            col = i % 3

            card = tk.Frame(
                self.grid_frame,
                bg="#ffffff",
                relief="solid",
                bd=1
            )

            card.grid(
                row=row,
                column=col,
                padx=12,
                pady=12,
                sticky="nsew"
            )

            # Kích thước card
            card.configure(
                width=370,
                height=325
            )

            card.grid_propagate(False)
            
            # HÌNH ẢNH XE
            car_image = self.load_image(
                car["image"],
                (340, 125)
            )

            if car_image:
                image_label = tk.Label(
                    card,
                    image=car_image,
                    bg="#ffffff"
                )
            else:
                image_label = tk.Label(
                    card,
                    text="Image not found",
                    bg="#eeeeee"
                )

            image_label.place(
                x=15,
                y=10,
                width=340,
                height=125
            )

            # Tên xe
            tk.Label(
                card,
                text=car["name"],
                font=("Helvetica", 14, "bold"),
                bg="#ffffff",
                fg="#081b1a",
                anchor="w"
            ).place(
                x=15, y=137,
                width=340,
                height=30
            )

            # Dòng xe
            tk.Label(
                card,
                text=f"Dòng xe: {car['model']}",
                font=("Helvetica", 10),
                bg="#ffffff",
                fg="#555555",
                anchor="w"
            ).place(
                x=15, y=160,
                width=340,
                height=25
            )

            # Năm sản xuất
            tk.Label(
                card,
                text=f"Năm sản xuất: {car['year']}",
                font=("Helvetica", 10),
                bg="#ffffff",
                fg="#555555",
                anchor="w"
            ).place(
                x=15, y=190,
                width=340,
                height=25
            )

            # Màu sắc
            tk.Label(
                card,
                text=f"Màu sắc: {car['color']}",
                font=("Helvetica", 10),
                bg="#ffffff",
                fg="#555555",
                anchor="w"
            ).place(
                x=15, y=210,
                width=340,
                height=25
            )

            # Giá xe
            tk.Label(
                card,
                text=f"Giá: {car['price']}",
                font=("Helvetica", 11, "bold"),
                bg="#ffffff",
                fg="#c0392b",
                anchor="w"
            ).place(
                x=15, y=245,
                width=340,
                height=25
            )

            # Nút xem chi tiết
            tk.Button(
                card,
                text="Xem chi tiết",
                bg="#2a7de1",
                fg="#ffffff",
                command=lambda c=car: self.show_car_detail(c)
            ).place(
                x=15, y=280,
                width=340,
                height=30
            )

        # Cấu hình 3 cột bằng nhau
        for col in range(3):
            self.grid_frame.grid_columnconfigure(
                col,
                weight=1,
                uniform="car_column"
            )

        # Cập nhật vùng cuộn sau khi render
        self.root.update_idletasks()

        self.update_scroll_region()

        # Đưa danh sách về đầu trang
        self.grid_canvas.yview_moveto(0)

    # TÌM KIẾM XE
    def on_search_btn(self, event=None):

        keyword = self.search_input.get().strip().lower()

        # Không nhập từ khóa -> hiện tất cả
        if keyword == "":
            self.render_cars(self.cars)
            return

        result = []

        for car in self.cars:

            search_data = " ".join([
                str(car["name"]),
                str(car["model"]),
                str(car["year"]),
                str(car["price"]),
                str(car["color"]),
                str(car["description"])
            ]).lower()

            if keyword in search_data:
                result.append(car)

        # Render kết quả
        self.render_cars(result)

    # XEM CHI TIẾT XE

    def show_car_detail(self, car):

        detail_window = tk.Toplevel(self.root)

        detail_window.title("Car Details")
        detail_window.geometry("400x350")
        detail_window.resizable(False, False)

        tk.Label(
            detail_window,
            text=car["name"],
            font=("Helvetica", 18, "bold")
        ).pack(pady=20)

        tk.Label(
            detail_window,
            text=f"Dòng xe: {car['model']}",
            font=("Helvetica", 12)
        ).pack(pady=5)

        tk.Label(
            detail_window,
            text=f"Năm sản xuất: {car['year']}",
            font=("Helvetica", 12)
        ).pack(pady=5)

        tk.Label(
            detail_window,
            text=f"Màu sắc: {car['color']}",
            font=("Helvetica", 12)
        ).pack(pady=5)

        tk.Label(
            detail_window,
            text=f"Giá: {car['price']}",
            font=("Helvetica", 12, "bold"),
            fg="#c0392b"
        ).pack(pady=5)

        tk.Label(
            detail_window,
            text=car["description"],
            font=("Helvetica", 10),
            wraplength=350
        ).pack(pady=15)

    # ĐĂNG XUẤT

    def on_logout_btn(self):
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginPage(root)
    root.mainloop()
