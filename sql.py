import os
import sqlite3


def create_database():
    if os.path.exists("market_stock.db") :
      os.remove("market_stock.db")

    conn = sqlite3.connect("market_stock.db")
    cursor = conn.cursor()
    return conn, cursor

def create_market_data_table(cursor):
    cursor.execute('''CREATE TABLE IF NOT EXISTS market_stock (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category VARCHAR(20) NOT NULL,
    product_name VARCHAR(50) NOT NULL,
    product_price INTEGER NOT NULL,
    date VARCHAR(50) NOT NULL,
    quantity INTEGER NOT NULL
    )'''
                   )

def insert_into_table(conn, cursor):
    product_list = [
        ("Fruit", "Apple", 15, "2025-09-30", 50),
        ("Fruit", "Banana", 12, "2025-09-30", 40),
        ("Fruit", "Orange", 18, "2025-09-30", 45),
        ("Fruit", "Grapes", 30, "2025-09-30", 25),
        ("Fruit", "Strawberry", 35, "2025-09-30", 20),

        ("Vegetable", "Tomato", 20, "2025-09-30", 60),
        ("Vegetable", "Cucumber", 18, "2025-09-30", 35),
        ("Vegetable", "Onion", 10, "2025-09-30", 80),
        ("Vegetable", "Potato", 12, "2025-09-30", 100),
        ("Vegetable", "Carrot", 15, "2025-09-30", 55),

        ("Dairy", "Milk", 25, "2025-09-30", 30),
        ("Dairy", "Cheese", 45, "2025-09-30", 20),
        ("Dairy", "Yogurt", 22, "2025-09-30", 28),
        ("Dairy", "Butter", 50, "2025-09-30", 15),
        ("Dairy", "Cream", 40, "2025-09-30", 18),

        ("Bakery", "Bread", 10, "2025-09-30", 100),
        ("Bakery", "Croissant", 22, "2025-09-30", 25),
        ("Bakery", "Bagel", 15, "2025-09-30", 40),
        ("Bakery", "Donut", 18, "2025-09-30", 35),
        ("Bakery", "Muffin", 20, "2025-09-30", 30),

        ("Beverage", "Orange Juice", 30, "2025-09-30", 15),
        ("Beverage", "Mineral Water", 8, "2025-09-30", 200),
        ("Beverage", "Cola", 18, "2025-09-30", 50),
        ("Beverage", "Tea", 12, "2025-09-30", 70),
        ("Beverage", "Coffee", 28, "2025-09-30", 40)
    ]

    cursor.executemany('''INSERT INTO 
    market_stock(category,product_name,product_price,date,quantity)
     VALUES (?,?,?,?,?)''',product_list)
    conn.commit()

def display_table( cursor):
    cursor.execute("SELECT * FROM market_stock")
    records = cursor.fetchall()
    for row in records:
        print(row)
    print("---------------------------")


def new_product(conn, cursor):
    category = input("kategori giriniz ")
    name = input("ad giriniz ")
    price = int(input("fiyat giriniz "))
    date = input("date giriniz (year-month-day)")
    quantity =int( input("miktar giriniz "))
    cursor.execute('''INSERT INTO 
     market_stock(category,product_name,product_price,date,quantity) VALUES  (?, ?, ?, ?, ?)''',
                   (category, name, price, date, quantity))
    conn.commit()

def delete_product(conn,cursor):
    silinecek_urun_id=int(input("silmek istediğiniz ürün id :  "))
    cursor.execute("DELETE FROM market_stock WHERE id=?",(silinecek_urun_id,))
    conn.commit()
    print("product deleted from the table")

def update(conn,cursor):
    id2 = int(input("hangi id deki urun değiştirilecek  "))
    while True:
        answer = input('''Yapmak istediğiniz işlemi seçiniz: \n
           1-Kategori değişikliği '0' \n
           2-Ürün isim değişikliği için '1' \n
           3-Fiyat değişiklik yapmak için '2'\n
           4-date değişiklik yapmak için '3'\n
           5-stok  güncellemesi '4'\n
           6-Çıkmak için 'Enter'a' basın  \n  
            ''')

        if answer == "":
            break

        elif answer == "0":
            category = input("yeni kategori:  ")
            cursor.execute("UPDATE market_stock SET category=? WHERE id=?",(category, id2))

        elif answer == "1":

            name = input("yeni isim:  ")
            cursor.execute("UPDATE market_stock SET product_name=? WHERE id=?",(name, id2))

        elif answer == "2":

            price = int(input("yeni fiyat:"))
            cursor.execute("UPDATE market_stock SET product_price=? WHERE id=?",(price, id2))

        elif answer == "3":
            date = input("güncel tarih:  ")
            cursor.execute("UPDATE market_stock SET date=? WHERE id=?",(date, id2))

        elif answer == "4":
            quantity = int(input("miktar:  "))
            cursor.execute("UPDATE market_stock SET quantity=? WHERE id=?",(quantity, id2))

        else:
            print("Yanlış bir tuşa bastınız lütfen tekrar deneyiniz. ")
            answer = input()


    conn.commit()
    print("product updated from the table")



def update_process(conn, cursor):
    while True:
        answer = input('''Ana Menü:
        0-Tabloyu Göster
        1-Ürün Sil
        2-Ürün Ekle
        3-Ürün Güncelle
        Çıkmak için çift Enter'a basın: ''')

        if answer == "":
            break
        elif answer == "0":
            display_table(cursor)


        elif answer == "1":
            delete_product(conn, cursor)
        elif answer == "2":
            new_product(conn, cursor)
        elif answer == "3":
            update(conn, cursor)
        else:
            print("Yanlış bir tuşa bastınız.")



def main():
    conn,cursor=create_database()
    try:
        create_market_data_table(cursor)
        insert_into_table(conn,cursor)
        update_process(conn,cursor)
        conn.commit()

    except sqlite3.Error as error:
        print(error)

    finally :
        conn.close()

if __name__ == '__main__':
    main()


















