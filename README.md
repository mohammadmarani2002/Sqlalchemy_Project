# 🗄️ SQLAlchemy Student & Course Management

## 📌 معرفی
این پروژه با استفاده از **SQLAlchemy ORM** یک سیستم مدیریت دانشجویان و دوره‌های آموزشی پیاده‌سازی کرده است.  
رابطه‌ی **یک به چند** بین دانشجو و دوره‌ها با استفاده از `ForeignKey` و `relationship` پیاده‌سازی شده است.

## 🛠️ تکنولوژی‌های استفاده‌شده
- Python 3.10+
- SQLAlchemy
- SQLite3

## 📂 ساختار پروژه


sqlalchemy_project/
│
├── models.py          # تعریف مدل‌های Student و Course
├── app.py             # برنامه اصلی با منوی تعاملی
├── app_student.py     # برنامه‌ی ساده‌ی مدیریت دانشجویان
└── requirements.txt   # لیست کتابخونه‌ها



## 🚀 نصب و اجرا


bash
# ۱. کلون کردن پروژه
git clone https://github.com/mohammadmarani2002/sqlalchemy_project.git
cd sqlalchemy_project

# ۲. ایجاد محیط مجازی
python -m venv venv
source venv/bin/activate  # برای لینوکس/مک
.\venv\Scripts\activate   # برای ویندوز

# ۳. نصب کتابخونه‌ها
pip install -r requirements.txt

# ۴. اجرا
python app.py


📸 نمونه خروجی

(اسکرین‌شات به‌زودی اضافه می‌شود)

👨‍💻 نویسنده

محمد مرانی
                                                                                                          https://github.com/mohammadmarani2002

📝 نکات

· منوی برنامه شامل ۹ گزینه برای مدیریت دانشجو و دوره‌هاست.
· با حذف دانشجو، دوره‌های مرتبط نیز به‌صورت خودکار حذف می‌شوند (CASCADE).
· از sessionmaker و declarative_base برای کار با دیتابیس استفاده شده است.
