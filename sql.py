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

def insert_into_table(cursor):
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

def display_table(conn,cursor):
    while True:
      answer=input('''Yapmak istediğiniz işlemi seçiniz: \n
        1-Ürün silmek için '0' \n
        2-Stok güncellemek için '1' \n
        3-Çıkmak için 'Enter'a' basın  \n  
         ''')
      if answer == "":
        break
      elif answer == "0":
        pass
      elif answer == "1":
          pass

      else:
        print("Yanlış bir tuşa bastınız lütfen tekrar deneyiniz. ")
        answer = input()




def change(conn,cursor):
    pass
def update_process(conn,cursor):
    while True:
        answer = input('''Yapmak istediğiniz işlemi seçiniz: \n
        1-Tablo görüntülemek için '0' \n
        2-Stok güncellemek için '1' \n
        3-Çıkmak için 'Enter'a' basın  \n
         
         ''')

        if answer == "":  # kullanıcı Enter'a bastıysa
            print("Programdan çıkılıyor...")
            break
        elif answer == "0":
            display_table(conn,cursor)
        elif answer == "1":
            change(conn,cursor)

        else:
            print("Yanlış bir tuşa bastınız lütfen tekrar deneyiniz. ")
            answer=input()


def main():
    conn,cursor=create_database()
    try:
        create_market_data_table(cursor)
        insert_into_table(cursor)
        update_process(conn,cursor)
        conn.commit()

    except sqlite3.Error as error:
        print(error)

    finally :
        conn.close()

if __name__ == '__main__':
    main()


















