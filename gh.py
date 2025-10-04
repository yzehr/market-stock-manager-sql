def display_table(cursor):
    cursor.execute("SELECT * FROM market_stock")
    records = cursor.fetchall()
    for row in records:
        print(row)
    print("---------------------------")

def new_product(conn, cursor):
    category = input("kategori giriniz: ")
    name = input("ad giriniz: ")
    price = int(input("fiyat giriniz: "))
    date = input("date giriniz: ")
    quantity = int(input("miktar giriniz: "))
    cursor.execute(
        "INSERT INTO market_stock(category,product_name,product_price,date,quantity) VALUES (?,?,?,?,?)",
        (category, name, price, date, quantity)
    )
    conn.commit()

def delete_product(conn, cursor):
    silinecek_urun_id = int(input("Silinecek ürün id: "))
    cursor.execute("DELETE FROM market_stock WHERE id=?", (silinecek_urun_id,))
    conn.commit()
    print("Product deleted.")

def update(conn,cursor):
    while True:
        answer = input('''Yapmak istediğiniz işlemi seçiniz: \n
           0-Ürün id değişikliği \n
           1-Kategori değişikliği \n
           2-Ürün isim değişikliği \n
           3-Fiyat değişikliği \n
           4-Date değişikliği \n
           5-Stok güncellemesi \n
           Çıkmak için Enter'a basın  \n  
        ''')

        if answer == "":
            break

        id2 = int(input("Hangi id değiştirilecek: "))

        if answer == "0":
            new_id = int(input("Yeni id: "))
            cursor.execute("UPDATE market_stock SET id=? WHERE id=?", (new_id, id2))
        elif answer == "1":
            category = input("Yeni kategori: ")
            cursor.execute("UPDATE market_stock SET category=? WHERE id=?", (category, id2))
        elif answer == "2":
            name = input("Yeni ürün adı: ")
            cursor.execute("UPDATE market_stock SET product_name=? WHERE id=?", (name, id2))
        elif answer == "3":
            price = int(input("Yeni fiyat: "))
            cursor.execute("UPDATE market_stock SET product_price=? WHERE id=?", (price, id2))
        elif answer == "4":
            date = input("Yeni tarih: ")
            cursor.execute("UPDATE market_stock SET date=? WHERE id=?", (date, id2))
        elif answer == "5":
            quantity = int(input("Yeni miktar: "))
            cursor.execute("UPDATE market_stock SET quantity=? WHERE id=?", (quantity, id2))
        else:
            print("Yanlış bir tuşa bastınız.")

    conn.commit()
