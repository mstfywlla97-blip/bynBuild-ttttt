import os, json, hashlib, random, urllib.parse, webbrowser
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty, ListProperty
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.utils import platform

BG = "#F0F4F8"
PRIMARY = "#2D3E50"
ACCENT = "#16A085"
RED = "#E74C3C"
WHITE = "#FFFFFF"
DB_FILE = "users.json"
ORDERS_FILE = "orders.json"
PRODUCTS = [
    ("كنبة عصرية", "500$", "قنفات"),
    ("طاولة طعام", "150$", "طاولات"),
    ("سرير مزدوج", "300$", "غرف نوم"),
    ("مزهرية ديكور", "25$", "ديكور"),
]

KV = r"""
#:import dp kivy.metrics.dp
ScreenManager:
    HomeScreen:
    LoginScreen:
    RegisterScreen:
    RecoverScreen:
    CartScreen:
    CheckoutScreen:
    OrdersScreen:
    AccountScreen:
    AdminScreen:

<Header@BoxLayout>:
    size_hint_y: None
    height: dp(58)
    padding: dp(10)
    canvas.before:
        Color:
            rgba: 0.176, 0.243, 0.314, 1
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: "🛋️ بيتك أجمل"
        bold: True
        font_size: "21sp"
        color: 0.086, 0.627, 0.506, 1

<ActionButton@Button>:
    size_hint_y: None
    height: dp(46)
    background_normal: ""
    background_color: 0.086, 0.627, 0.506, 1
    color: 1,1,1,1
    bold: True

<HomeScreen>:
    name: "home"
    BoxLayout:
        orientation: "vertical"
        Header:
        ScrollView:
            do_scroll_x: False
            BoxLayout:
                orientation: "vertical"
                padding: dp(16)
                spacing: dp(10)
                size_hint_y: None
                height: self.minimum_height
                Label:
                    text: "مرحباً بك في متجر بيتك أجمل"
                    font_size: "20sp"
                    bold: True
                    color: 0.17,0.24,0.31,1
                    size_hint_y: None
                    height: dp(45)
                Label:
                    text: "الأقسام والمنتجات"
                    font_size: "17sp"
                    color: 0.17,0.24,0.31,1
                    size_hint_y: None
                    height: dp(32)
                ActionButton:
                    text: "قنفات"
                    on_release: app.show_category("قنفات")
                ActionButton:
                    text: "طاولات"
                    on_release: app.show_category("طاولات")
                ActionButton:
                    text: "غرف نوم"
                    on_release: app.show_category("غرف نوم")
                ActionButton:
                    text: "ديكور"
                    on_release: app.show_category("ديكور")
                Label:
                    text: "كل المنتجات"
                    font_size: "17sp"
                    bold: True
                    color: 0.17,0.24,0.31,1
                    size_hint_y: None
                    height: dp(32)
                GridLayout:
                    id: product_list
                    cols: 1
                    spacing: dp(8)
                    size_hint_y: None
                    height: self.minimum_height
                ActionButton:
                    text: "🛒 عربة التسوق"
                    on_release: app.go("cart")
                ActionButton:
                    text: "طلباتي وتتبع الطلب"
                    on_release: app.open_orders()
                ActionButton:
                    text: "حسابي / تسجيل الدخول"
                    on_release: app.open_account()
<LoginScreen>:
    name: "login"
    BoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(10)
        Header:
        Label:
            text: "تسجيل الدخول"
            font_size: "22sp"
            color: 0.17,0.24,0.31,1
            size_hint_y: None
            height: dp(50)
        TextInput:
            id: username
            hint_text: "اسم المستخدم"
            multiline: False
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: password
            hint_text: "كلمة المرور"
            password: True
            multiline: False
            size_hint_y: None
            height: dp(48)
        ActionButton:
            text: "دخول"
            on_release: app.login(root.ids.username.text, root.ids.password.text)
        ActionButton:
            text: "إنشاء حساب جديد"
            on_release: app.go("register")
        ActionButton:
            text: "نسيت كلمة المرور؟"
            on_release: app.go("recover")
        Widget:
<RegisterScreen>:
    name: "register"
    BoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(8)
        Header:
        Label:
            text: "إنشاء حساب جديد"
            color: 0.17,0.24,0.31,1
            font_size: "21sp"
            size_hint_y: None
            height: dp(42)
        TextInput:
            id: username
            hint_text: "اسم المستخدم"
            multiline: False
            size_hint_y: None
            height: dp(44)
        TextInput:
            id: password
            hint_text: "كلمة المرور"
            password: True
            multiline: False
            size_hint_y: None
            height: dp(44)
        TextInput:
            id: confirm
            hint_text: "تأكيد كلمة المرور"
            password: True
            multiline: False
            size_hint_y: None
            height: dp(44)
        TextInput:
            id: phone
            hint_text: "رقم الهاتف"
            multiline: False
            size_hint_y: None
            height: dp(44)
        TextInput:
            id: answer
            hint_text: "إجابة سؤال الأمان (مدينتك المفضلة)"
            multiline: False
            size_hint_y: None
            height: dp(44)
        ActionButton:
            text: "تسجيل"
            on_release: app.register(root.ids.username.text, root.ids.password.text, root.ids.confirm.text, root.ids.phone.text, root.ids.answer.text)
        ActionButton:
            text: "رجوع"
            on_release: app.go("login")
<RecoverScreen>:
    name: "recover"
    BoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(10)
        Header:
        Label:
            text: "استعادة كلمة المرور"
            color: 0.17,0.24,0.31,1
            font_size: "20sp"
            size_hint_y: None
            height: dp(45)
        TextInput:
            id: username
            hint_text: "اسم المستخدم"
            multiline: False
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: answer
            hint_text: "إجابة سؤال الأمان"
            multiline: False
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: newpass
            hint_text: "كلمة المرور الجديدة"
            password: True
            multiline: False
            size_hint_y: None
            height: dp(48)
        ActionButton:
            text: "تغيير كلمة المرور"
            on_release: app.recover(root.ids.username.text, root.ids.answer.text, root.ids.newpass.text)
        ActionButton:
            text: "رجوع"
            on_release: app.go("login")
<CartScreen>:
    name: "cart"
    BoxLayout:
        orientation: "vertical"
        padding: dp(14)
        spacing: dp(8)
        Header:
        Label:
            text: "عربة التسوق"
            color: 0.17,0.24,0.31,1
            font_size: "21sp"
            size_hint_y: None
            height: dp(42)
        ScrollView:
            GridLayout:
                id: cart_list
                cols: 1
                spacing: dp(6)
                size_hint_y: None
                height: self.minimum_height
        ActionButton:
            text: "إتمام الشراء"
            on_release: app.checkout_start()
        ActionButton:
            text: "العودة للرئيسية"
            on_release: app.go("home")
<CheckoutScreen>:
    name: "checkout"
    BoxLayout:
        orientation: "vertical"
        padding: dp(18)
        spacing: dp(8)
        Header:
        Label:
            text: "بيانات الطلب والدفع"
            color: 0.17,0.24,0.31,1
            font_size: "20sp"
            size_hint_y: None
            height: dp(42)
        Label:
            text: "طريقة الدفع: التواصل لتأكيد التحويل بعد إرسال الطلب"
            color: 0.17,0.24,0.31,1
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: fullname
            hint_text: "اسم المستلم"
            multiline: False
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: phone
            hint_text: "رقم الهاتف"
            multiline: False
            size_hint_y: None
            height: dp(48)
        TextInput:
            id: address
            hint_text: "العنوان"
            multiline: False
            size_hint_y: None
            height: dp(48)
        ActionButton:
            text: "تأكيد الطلب وإرسال واتساب"
            on_release: app.submit_order(root.ids.fullname.text, root.ids.phone.text, root.ids.address.text)
        ActionButton:
            text: "رجوع للسلة"
            on_release: app.go("cart")
<OrdersScreen>:
    name: "orders"
    BoxLayout:
        orientation: "vertical"
        padding: dp(14)
        spacing: dp(8)
        Header:
        Label:
            text: "طلباتي وتتبعها"
            color: 0.17,0.24,0.31,1
            font_size: "20sp"
            size_hint_y: None
            height: dp(42)
        ScrollView:
            GridLayout:
                id: orders_list
                cols: 1
                spacing: dp(8)
                size_hint_y: None
                height: self.minimum_height
        ActionButton:
            text: "رجوع"
            on_release: app.go("home")
<AccountScreen>:
    name: "account"
    BoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(9)
        Header:
        Label:
            id: welcome
            text: "حسابي"
            color: 0.17,0.24,0.31,1
            font_size: "20sp"
            size_hint_y: None
            height: dp(48)
        ActionButton:
            id: admin_btn
            text: "لوحة تحكم المسؤول"
            on_release: app.admin_auth()
        ActionButton:
            text: "تسجيل الدخول / إنشاء حساب"
            on_release: app.go("login")
        ActionButton:
            text: "تسجيل الخروج"
            on_release: app.logout()
        ActionButton:
            text: "رجوع"
            on_release: app.go("home")
<AdminScreen>:
    name: "admin"
    BoxLayout:
        orientation: "vertical"
        padding: dp(14)
        spacing: dp(8)
        Header:
        Label:
            text: "إدارة الطلبات"
            color: 0.17,0.24,0.31,1
            font_size: "20sp"
            size_hint_y: None
            height: dp(42)
        ScrollView:
            GridLayout:
                id: admin_list
                cols: 1
                spacing: dp(8)
                size_hint_y: None
                height: self.minimum_height
        ActionButton:
            text: "رجوع"
            on_release: app.go("account")
"""

def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

class FurnitureApp(App):
    current_user = None
    is_admin = False
    cart = []

    def build(self):
        self.title = "بيتك أجمل"
        self.root = Builder.load_string(KV)
        self.data_dir = self.user_data_dir
        self.db_path = os.path.join(self.data_dir, DB_FILE)
        self.orders_path = os.path.join(self.data_dir, ORDERS_FILE)
        self.load_data()
        self.load_session()
        self.refresh_products()
        return self.root

    def load_data(self):
        if not os.path.exists(self.db_path):
            with open(self.db_path, "w", encoding="utf-8") as f: json.dump({}, f)
        if not os.path.exists(self.orders_path):
            with open(self.orders_path, "w", encoding="utf-8") as f: json.dump([], f)
        users = self.read_json(self.db_path, {})
        if "admin" not in users:
            users["admin"] = {"password": digest("admin123"), "is_admin": True,
                              "phone": "", "security_answer": digest("admin")}
            self.write_json(self.db_path, users)

    def read_json(self, path, default):
        try:
            with open(path, "r", encoding="utf-8") as f: return json.load(f)
        except Exception: return default

    def write_json(self, path, data):
        with open(path, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, indent=2)

    def load_session(self):
        s = self.read_json(os.path.join(self.data_dir, "session.json"), {})
        self.current_user = s.get("username")
        self.is_admin = bool(s.get("is_admin", False))

    def save_session(self):
        self.write_json(os.path.join(self.data_dir, "session.json"),
                        {"username": self.current_user, "is_admin": self.is_admin})

    def popup(self, title, message):
        box = BoxLayout(orientation="vertical", padding=12, spacing=10)
        box.add_widget(Label(text=message, halign="center"))
        btn = Button(text="حسناً", size_hint_y=None, height=44)
        box.add_widget(btn)
        pop = Popup(title=title, content=box, size_hint=(.86, .34))
        btn.bind(on_release=pop.dismiss)
        pop.open()

    def go(self, screen):
        self.root.current = screen
        if screen == "cart": self.refresh_cart()
        if screen == "orders": self.refresh_orders()
        if screen == "account": self.refresh_account()
        if screen == "admin": self.refresh_admin()

    def refresh_products(self, category=None):
        box = self.root.get_screen("home").ids.product_list
        box.clear_widgets()
        items = [p for p in PRODUCTS if not category or p[2] == category]
        for name, price, cat in items:
            row = BoxLayout(size_hint_y=None, height=58, spacing=6)
            row.add_widget(Label(text=f"{name}  •  {price}", color=(.17,.24,.31,1)))
            b = Button(text="أضف للسلة", size_hint_x=.38, background_normal="", background_color=(.91,.28,.23,1))
            b.bind(on_release=lambda _b, n=name, pr=price: self.add_cart(n, pr))
            row.add_widget(b); box.add_widget(row)

    def show_category(self, category):
        self.refresh_products(category)
        self.go("home")

    def add_cart(self, name, price):
        self.cart.append({"name": name, "price": price})
        self.popup("تم", f"تمت إضافة {name} إلى السلة")

    def refresh_cart(self):
        box = self.root.get_screen("cart").ids.cart_list
        box.clear_widgets()
        if not self.cart:
            box.add_widget(Label(text="السلة فارغة", size_hint_y=None, height=48))
        for item in self.cart:
            box.add_widget(Label(text=f"{item['name']} - {item['price']}", size_hint_y=None, height=42))

    def checkout_start(self):
        if not self.cart:
            self.popup("تنبيه", "السلة فارغة")
        elif not self.current_user:
            self.popup("تسجيل الدخول", "سجّل الدخول أولاً لإتمام الطلب")
            self.go("login")
        else:
            self.go("checkout")

    def submit_order(self, name, phone, address):
        name, phone, address = name.strip(), phone.strip(), address.strip()
        if not all((name, phone, address)):
            self.popup("خطأ", "يرجى ملء جميع الحقول")
            return
        orders = self.read_json(self.orders_path, [])
        oid = str(random.randint(10000, 99999))
        orders.append({"id": oid, "user": self.current_user, "items": list(self.cart),
                       "name": name, "phone": phone, "address": address, "status": "قيد المراجعة"})
        self.write_json(self.orders_path, orders)
        self.cart.clear()
        msg = urllib.parse.quote(f"مرحباً، أريد تأكيد الطلب رقم {oid}. الاسم: {name}")
        self.open_external("https://wa.me/9647821291268?text=" + msg)
        self.popup("نجاح", f"تم تسجيل طلبك. رقم الطلب: {oid}")
        self.go("orders")

    def open_external(self, url):
        if platform == "android":
            from jnius import autoclass
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Intent = autoclass("android.content.Intent")
            Uri = autoclass("android.net.Uri")
            intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
            PythonActivity.mActivity.startActivity(intent)
        else:
            webbrowser.open(url)

    def login(self, username, password):
        username, password = username.strip(), password.strip()
        users = self.read_json(self.db_path, {})
        if username in users and users[username]["password"] == digest(password):
            self.current_user = username
            self.is_admin = bool(users[username].get("is_admin", False))
            self.save_session()
            self.popup("نجاح", "تم تسجيل الدخول")
            self.go("home")
        else: self.popup("خطأ", "اسم المستخدم أو كلمة المرور غير صحيحة")

    def register(self, username, password, confirm, phone, answer):
        username, phone, answer = username.strip(), phone.strip(), answer.strip()
        if not all((username, password, phone, answer)):
            self.popup("خطأ", "يرجى ملء جميع الحقول"); return
        if password != confirm:
            self.popup("خطأ", "كلمتا المرور غير متطابقتين"); return
        users = self.read_json(self.db_path, {})
        if username in users:
            self.popup("خطأ", "اسم المستخدم موجود مسبقاً"); return
        users[username] = {"password": digest(password), "is_admin": False,
                           "phone": phone, "security_answer": digest(answer)}
        self.write_json(self.db_path, users)
        self.popup("نجاح", "تم إنشاء الحساب. يمكنك تسجيل الدخول الآن")
        self.go("login")

    def recover(self, username, answer, newpass):
        users = self.read_json(self.db_path, {})
        if not newpass.strip():
            self.popup("خطأ", "أدخل كلمة المرور الجديدة"); return
        if username in users and users[username]["security_answer"] == digest(answer.strip()):
            users[username]["password"] = digest(newpass.strip())
            self.write_json(self.db_path, users)
            self.popup("نجاح", "تم تغيير كلمة المرور")
            self.go("login")
        else: self.popup("خطأ", "بيانات الاستعادة غير صحيحة")

    def open_account(self):
        self.go("account")

    def refresh_account(self):
        screen = self.root.get_screen("account")
        screen.ids.welcome.text = ("مرحباً، " + self.current_user) if self.current_user else "لم تسجل الدخول"
        screen.ids.admin_btn.opacity = 1 if self.is_admin else 0
        screen.ids.admin_btn.disabled = not self.is_admin

    def logout(self):
        self.current_user = None; self.is_admin = False
        self.save_session()
        self.popup("تم", "تم تسجيل الخروج")
        self.go("home")

    def open_orders(self):
        if not self.current_user:
            self.popup("تنبيه", "سجّل الدخول لعرض طلباتك")
            self.go("login")
        else: self.go("orders")

    def refresh_orders(self):
        box = self.root.get_screen("orders").ids.orders_list
        box.clear_widgets()
        orders = [o for o in self.read_json(self.orders_path, []) if o.get("user") == self.current_user]
        if not orders: box.add_widget(Label(text="لا توجد طلبات حالياً", size_hint_y=None, height=48))
        for o in orders:
            box.add_widget(Label(text=f"رقم الطلب: {o['id']}   |   الحالة: {o['status']}",
                                 size_hint_y=None, height=55, color=(.17,.24,.31,1)))

    def admin_auth(self):
        if not self.is_admin:
            self.popup("مرفوض", "هذه الصفحة للمسؤول فقط"); return
        self.popup("رمز المسؤول", "لأمان التطبيق يجب تغيير كلمة مرور المدير الافتراضية قبل النشر.")
        self.go("admin")

    def refresh_admin(self):
        box = self.root.get_screen("admin").ids.admin_list
        box.clear_widgets()
        orders = self.read_json(self.orders_path, [])
        if not orders: box.add_widget(Label(text="لا توجد طلبات حالياً", size_hint_y=None, height=48))
        statuses = ["قيد المراجعة", "موافق عليه", "قيد الشحن", "تم التوصيل"]
        for order in orders:
            row = BoxLayout(size_hint_y=None, height=68, spacing=6)
            row.add_widget(Label(text=f"#{order['id']} • {order['user']} • {order['status']}"))
            btn = Button(text="تحديث", size_hint_x=.28)
            btn.bind(on_release=lambda _b, oid=order["id"]: self.update_status(oid))
            row.add_widget(btn); box.add_widget(row)

    def update_status(self, oid):
        orders = self.read_json(self.orders_path, [])
        statuses = ["قيد المراجعة", "موافق عليه", "قيد الشحن", "تم التوصيل"]
        for o in orders:
            if o["id"] == oid:
                o["status"] = statuses[(statuses.index(o["status"]) + 1) % len(statuses)]
        self.write_json(self.orders_path, orders)
        self.refresh_admin()

if __name__ == "__main__":
    FurnitureApp().run()
