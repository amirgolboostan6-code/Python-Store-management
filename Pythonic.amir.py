
# پروژه سیستم مدیریت فروشگاه

products = []
total_sales = 0


# تابع ثبت کالا
def add_product():
    name = input("نام کالا را وارد کنید: ")
    price = int(input("قیمت کالا را وارد کنید: "))
    count = int(input("تعداد کالا را وارد کنید: "))

    if price > 0 and count > 0:
        product = [name, price, count]
        products.append(product)
        print("کالا با موفقیت ثبت شد.")
    else:
        print("قیمت و تعداد باید بیشتر از صفر باشند.")


# تابع نمایش کالاها
def show_products():
    if len(products) == 0:
        print("فروشگاه هیچ کالایی ندارد.")
    else:
        print("\n--- لیست کالاها ---")

        for product in products:
            print("نام:", product[0])
            print("قیمت:", product[1])
            print("موجودی:", product[2])
            print("----------------")


# تابع جستجوی کالا
def search_product():
    name = input("نام کالای مورد نظر را وارد کنید: ")
    found = False

    for product in products:
        if product[0] == name:
            print("کالا پیدا شد.")
            print("قیمت:", product[1])
            print("موجودی:", product[2])
            found = True

    if found == False:
        print("کالا پیدا نشد.")


# تابع فروش کالا
def sell_product():
    global total_sales

    name = input("نام کالای مورد نظر برای فروش: ")
    count = int(input("تعداد مورد نظر: "))

    for product in products:
        if product[0] == name:
            if count > 0 and product[2] >= count:
                price = product[1] * count
                product[2] -= count
                total_sales += price

                print("فروش با موفقیت انجام شد.")
                print("مبلغ پرداختی:", price)
                print("موجودی باقی مانده:", product[2])
            else:
                print("موجودی کافی نیست یا تعداد نامعتبر است.")

            return

    print("کالا پیدا نشد.")


# تابع گزارش فروش
def show_report():
    print("\n--- گزارش فروشگاه ---")
    print("تعداد انواع کالا:", len(products))
    print("مجموع مبلغ فروش:", total_sales)


# منوی اصلی برنامه
while True:

    print("\n====== مدیریت فروشگاه ======")
    print("1. ثبت کالای جدید")
    print("2. نمایش کالاها")
    print("3. جستجوی کالا")
    print("4. فروش کالا")
    print("5. گزارش فروش")
    print("6. خروج")

    choice = input("لطفا گزینه مورد نظر را انتخاب کنید: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        show_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        sell_product()

    elif choice == "5":
        show_report()

    elif choice == "6":
        print("از استفاده شما متشکریم.")
        break

    else:
        print("گزینه انتخاب شده معتبر نیست.")
