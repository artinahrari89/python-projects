# سیستم بررسی نمرات دانشجویان
# اطلاعات پنج دانشجو به شکل زیر ذخیره شده است:
# students = ["Ali", "Sara", "Reza", "Nima", "Mina"]
# برنامه‌ای بنویسید که نمره هر دانشجو را از کاربر دریافت کند.
# دانشجویان با نمره کمتر از ۱۰ در لیست failed، دانشجویان با نمره ۱۰ تا کمتر از ۱۷ در لیست passed و دانشجویان با نمره ۱۷ تا ۲۰ در لیست excellent ذخیره شوند.
# در پایان، علاوه بر نمایش لیست‌ها، نام دانشجویی که بالاترین نمره را کسب کرده است مشخص شود.
# فرض کنید نمرات واردشده بین صفر تا ۲۰ هستند.


students = ["Ali", "Sara", "Reza", "Nima", "Mina"]
failed = []
passed = []
excellent = []
max_grade = -1
top_student = ""
for i in students:
    grade = float(input(f'enter the grade of {i}:'))
    if grade < 10:
        failed.append(i)
    elif grade < 17:
        passed.append(i)
    elif grade > 17:
        excellent.append(i)
    if grade > max_grade:
        max_grade = grade
        top_student = i
print("failed students:" , failed)
print("passed students:" , passed)
print("excellent students:" , excellent)
print("top student:" , top_student)
print("highest grade" , max_grade) 