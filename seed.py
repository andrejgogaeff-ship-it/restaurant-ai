from db import init_db, get_conn

MENU = [
    ("Паста карбонара", "Спагетти, гуанчале, пекорино, яйцо", 590, "паста"),
    ("Маргарита", "Томаты, моцарелла, базилик", 490, "пицца"),
    ("Пепперони", "Томаты, моцарелла, пепперони", 620, "пицца"),
    ("Цезарь с курицей", "Романо, курица, пармезан, сухарики", 450, "салат"),
    ("Тирамису", "Классический десерт", 320, "десерт"),
    ("Эспрессо", "Двойной", 180, "напиток"),
]

if __name__ == "__main__":
    init_db()
    with get_conn() as conn:
        count = conn.execute("SELECT COUNT(*) FROM menu").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO menu (name, description, price, category) VALUES (?, ?, ?, ?)",
                MENU,
            )
            print(f"Добавлено {len(MENU)} позиций меню")
        else:
            print("Меню уже заполнено, пропускаю")