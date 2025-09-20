from logic import DB_Manager
from config import *
from telebot import TeleBot
import sqlite3
from datetime import datetime

bot = TeleBot(TOKEN)

conn = sqlite3.connect('Airport.db', check_same_thread=False)
cur = conn.cursor()

# Комманда start
@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(message.chat.id, """
✈️ Привет! Я — Авиабот. Помогу вам выбрать рейс на самолёт.
                     
🔹 Сначала создайте аккаунт:
используйте '/create_account' и введите:
имя, фамилию и дату рождения.
                     
После создания аккаунта вы получите сообщение с вашими данными и вашим уникальным ID пассажира.

⚠️Запомните этот ID — он понадобится для входа и удаления аккаунта.

Если у вас уже есть аккаунт, то войдите в него используя '/login <Ваш ID>'.
Чтобы выйти из аккаунта используйте '/logout'.

⚠️ Чтобы удалить ваш аккаунт используйте команду '/delete_account'
                     
🛫 Регистрация на рейс:

1️⃣ Используйте команду /Flights.
Я покажу список доступных рейсов.
Чтобы выбрать рейс, используйте команду:
👉 /My_Flights <номер рейса> (например: номер рейса = JL010)
                     
2️⃣ Используйте команду /Seats.
Я выведу список доступных мест:
                     
У окна слева → A001, A002…
В проходе слева → C001, C002…
У окна справа → F001, F002…
В проходе справа → D001, D002…
                     
Чтобы выбрать место, используйте команду:
👉 /My_Seats <номер места> (например: номер место = A001)

🎉 После чего вы успешно зарегистрироваетесь на рейс.

📖 Команды Авиабота:
/start - запускает бота.
/help - выводит список всех доступных команд.
/create_account - Создание нового аккаунт.
/login - Вход в ваш аккаунт.
/logout - Выход из вашего аккаунта.
/delete_account - Удаление вашего аккаунта по ИД.
/Flights - выводит список всех доступных рейсов.
/My_Flights <номер рейса> - выбрать рейс по его номеру.
/Seats - показать список доступных мест на выбранном рейсе.
/My_Seats <номер места> - выбрать место на рейсе.
/My_Tickets - выводит ваш билет.
""")


# Комманда help
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(message.chat.id, """
📖 Доступные команды:
/start - запускает бота.
/help - выводит список всех доступных команд.
/create_account - Создание нового аккаунт.
/login - Вход в ваш аккаунт.
/logout - Выход из вашего аккаунта.
/delete_account - Удаление вашего аккаунта по ИД.
/Flights - выводит список всех доступных рейсов.
/My_Flights <номер рейса> - выбрать рейс по его номеру.
/Seats - показать список доступных мест на выбранном рейсе.
/My_Seats <номер места> - выбрать место на рейсе.
/My_Tickets - выводит ваш билет.
""")


# Команда create_account
@bot.message_handler(commands=['create_account'])
def create_account(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    if cur.fetchone():
        bot.send_message(message.chat.id, "⚠️ У вас уже есть аккаунт. Используйте /logout, чтобы выйти.")
        return
    
    msg = bot.send_message(message.chat.id,"Введите ваше имя, фамилию и дату рождения (пример: Кирилл Иванов 01.01.2010):")
    bot.register_next_step_handler(msg, create_new_account, telegram_id)

def create_new_account(message, telegram_id):
    try:
        user_name, user_surname, user_birth_date = message.text.split()
        user_birth_date = datetime.strptime(user_birth_date, "%d.%m.%Y")
        cur.execute("SELECT MAX(user_id) FROM Users")
        result = cur.fetchone()[0]
        user_id = 11111111 if result is None else result + 1

        cur.execute(
            "INSERT INTO Users (user_name, user_year, user_id, telegram_id) VALUES (?, ?, ?, ?)",
            (f"{user_name} {user_surname}", user_birth_date, user_id, telegram_id)
        )
        conn.commit()
        bot.send_message(message.chat.id, f"✅ Аккаунт создан! Ваш user_id: {user_id}")
    except Exception:
        bot.send_message(message.chat.id, f"⚠️ Ошибка! Введите данные в формате: Имя Фамилия ДатаРождения")

# Вход в аккаунт
@bot.message_handler(commands=['login'])
def login(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    if cur.fetchone():
        bot.send_message(message.chat.id, "⚠️ Вы уже вошли аккаунт. Используйте /logout, чтобы выйти.")
        return
    try:
        user_id = int(message.text.split()[1])
        cur.execute("SELECT user_name FROM Users WHERE user_id = ?", (user_id,))
        user = cur.fetchone()
        if not user:
            bot.send_message(message.chat.id, "❌ Пользователь с таким ID не найден. Создайте аккаунт через /create_account")
        user_name = user[0]  # извлекаем имя пользователя из базы
        cur.execute("UPDATE Users SET telegram_id = ? WHERE user_id = ?", (telegram_id, user_id))
        conn.commit()
        bot.send_message(message.chat.id, f"✅ Вы вошли в аккаунт {user_name}!")
    except:
        bot.send_message(message.chat.id, "Используйте формат команды: /login <user_id>")


# Выход из аккаунта
@bot.message_handler(commands=['logout'])
def logout(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    result = cur.fetchone()
    if not result:
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return
    
    cur.execute("UPDATE Users SET telegram_id = NULL WHERE telegram_id = ?", (telegram_id,))
    conn.commit()
    bot.send_message(message.chat.id, "✅ Вы вышли из аккаунта.")


# Команда delete_account
@bot.message_handler(commands=['delete_account'])
def delete(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    result = cur.fetchone()
    if not result:
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return
    
    msg = bot.send_message(message.chat.id, "⚠️ Вы точно хотите удалить аккаунт? Напишите 'удалить этот аккаунт' для подтверждения.")
    bot.register_next_step_handler(msg, confirm_delete)

def confirm_delete(message):
    if message.text.lower() == "удалить этот аккаунт":
        msg = bot.send_message(message.chat.id, "Введите ваш ID, чтобы удалить аккаунт:")
        bot.register_next_step_handler(msg, delete_account)
    else:
        bot.send_message(message.chat.id, "❌ Удаление аккаунта отменено.")

def delete_account(message):
    try:
        user_id = int(message.text)
        cur.execute("SELECT * FROM Users WHERE user_id = ?", (user_id,))
        user = cur.fetchone()
        if user is None:
            bot.send_message(message.chat.id, "Аккаунт с таким ID не найден!")
            return
        cur.execute("DELETE FROM Users WHERE user_id = ?", (user_id,))
        conn.commit()
        bot.send_message(message.chat.id, f"✅ Аккаунт с ID {user_id} успешно удалён!")
    except Exception as e:
        bot.send_message(message.chat.id, f"Ошибка при удалении: {e}")


# Команда Flights
@bot.message_handler(commands=['Flights'])
def show_flights(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    result = cur.fetchone()
    if not result:
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return
    cur.execute("SELECT flight_number, departure_city, arrival_city, departure_time, arrival_time FROM Flights")
    flights = cur.fetchall()
    text = "🛫 Доступные рейсы:\n\n"
    for f in flights:
        text += f"{f[0]}: {f[1]} → {f[2]}, Вылет: {f[3]}, Прилет: {f[4]}\n\n"
    bot.send_message(message.chat.id, text)


# Команда My_Flights
@bot.message_handler(commands=['My_Flights'])
def choose_flight(message):
    telegram_id = message.from_user.id
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    result = cur.fetchone()
    if not result:
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return
    
    try:
        flight_number = message.text.split()[1]
    except IndexError:
        bot.send_message(message.chat.id, "Используйте формат команды: /My_Flights <номер рейса>")
        return
    
    # Проверяем, существует ли рейс
    cur.execute("SELECT Flights_id FROM Flights WHERE flight_number = ?", (flight_number,))
    flight = cur.fetchone()
    if not flight:
        bot.send_message(message.chat.id, "⚠️ Рейс не найден!")
        return

    # Проверяем, есть ли уже билет на этот рейс
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    user_id = cur.fetchone()[0]
    cur.execute("SELECT flight_number FROM Tickets WHERE flight_number = ? AND user_id = ?", (flight_number, user_id))
    if cur.fetchone():
        bot.send_message(message.chat.id, f"⚠️ Вы уже выбрали рейс {flight_number}. Выберите другой!")
        return

    # Проверка, есть ли уже билет у пользователя
    cur.execute("SELECT flight_number, seat_place FROM Tickets WHERE user_id = ?", (user_id,))
    ticket = cur.fetchone()
    if ticket:
        existing_flight, seat_place = ticket
        if seat_place is None:  # билет есть, но место не выбрано
            bot.send_message(message.chat.id, f"⚠️ Вы уже выбрали рейс {existing_flight}, сначала выберите место через /My_Seats")
            return
        if seat_place:
            cur.execute("INSERT INTO Tickets (flight_number, user_id) VALUES (?, ?)", (flight_number, user_id))
            conn.commit()
            bot.send_message(message.chat.id, f"✅ Вы выбрали рейс {flight_number}. Теперь выберите место через /Seats")
            return
        else:
            bot.send_message(message.chat.id, f"⚠️ У вас уже есть билет на рейс {existing_flight}. Вы не можете выбрать другой рейс.")
            return

    # Создаём новую запись в Tickets
    cur.execute("INSERT INTO Tickets (flight_number, user_id) VALUES (?, ?)", (flight_number, user_id))
    conn.commit()

    bot.send_message(message.chat.id, f"✅ Вы выбрали рейс {flight_number}. Теперь выберите место через /Seats")


@bot.message_handler(commands=['Seats'])
def show_seats(message):
    telegram_id = message.from_user.id

    # Проверка входа
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    if not cur.fetchone():
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return

    # Берём последний билет с пустым seat_place (незавершённый рейс)
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    user_id = cur.fetchone()[0]
    cur.execute("""SELECT flight_number FROM Tickets WHERE user_id = ? AND seat_place IS NULL ORDER BY Ticket_id DESC LIMIT 1""", (user_id,))
    row = cur.fetchone()

    if not row:
        bot.send_message(message.chat.id, "⚠️ Сначала выберите рейс: /My_Flights <номер рейса>")
        return

    flight_number = row[0]

    # Получаем места для выбранного рейса
    cur.execute("""SELECT seat_place, is_taken FROM Seats WHERE Flights_id = (SELECT Flights_id FROM Flights WHERE flight_number = ?)ORDER BY seat_place""", (flight_number,))
    seats_data = cur.fetchall()

    if not seats_data:
        bot.send_message(message.chat.id, "❌ Места для этого рейса не найдены.")
        return

    # Группируем по рядам
    rows = {}
    for seat, is_taken in seats_data:
        row_number = seat[1:]  # например, '001'
        if row_number not in rows:
            rows[row_number] = {"A": "", "C": "", "D": "", "F": ""}
        rows[row_number][seat[0]] = f"{seat}{'❌' if is_taken else '✅'}"

    # Строим текст
    text = f"💺 Доступные места для рейса {flight_number}:\n\n"
    text += "A (окно слева) | C (проход слева)\nD (проход справа) | F (окно справа)\n"
    text += "-----------------------------------------------------\n"
    for row_number, seats_dict in sorted(rows.items()):
        text += f"{seats_dict['A']:>6} {seats_dict['C']:>6} {seats_dict['D']:>6} {seats_dict['F']:>6}\n"

    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['My_Seats'])
def choose_seat(message):
    telegram_id = message.from_user.id

    # Проверка входа
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    if not cur.fetchone():
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return

    # Берём последний незавершённый билет (без seat_place или user_name)
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    user_id = cur.fetchone()[0]
    cur.execute("""SELECT flight_number FROM Tickets WHERE user_id = ? AND (seat_place IS NULL OR user_name IS NULL) ORDER BY Ticket_id DESC LIMIT 1""", (user_id,))
    result = cur.fetchone()

    if not result:
        bot.send_message(message.chat.id, "⚠️ Сначала выберите рейс: /My_Flights <номер рейса>")
        return

    flight_number = result[0]

    # Проверяем, что пользователь указал место
    try:
        seat_place = message.text.split()[1]
    except IndexError:
        bot.send_message(message.chat.id, "⚠️ Используйте формат команды: /My_Seats <место> (например: /My_Seats A001)")
        return

    # Проверяем, существует ли такое место и не занято ли оно
    cur.execute("""SELECT Seats_id, is_taken FROM Seats WHERE seat_place = ? AND Flights_id = (SELECT Flights_id FROM Flights WHERE flight_number = ?)""", (seat_place, flight_number))
    seat = cur.fetchone()

    if not seat:
        bot.send_message(message.chat.id, f"❌ Место {seat_place} не найдено.")
        return
    if seat[1] == 1:
        bot.send_message(message.chat.id, f"❌ Место {seat_place} уже занято.")
        return

    # Получаем имя пользователя
    cur.execute("SELECT user_name FROM Users WHERE telegram_id = ?", (telegram_id,))
    user_name = cur.fetchone()[0]

    # Обновляем Tickets (добавляем выбранное место и имя пользователя)
    cur.execute("""UPDATE Tickets SET seat_place = ?, user_name = ? WHERE user_id = ? AND flight_number = ? AND (seat_place IS NULL OR user_name IS NULL)""", (seat_place, user_name, user_id, flight_number))

    # Обновляем Seats (ставим, что место занято)
    cur.execute("UPDATE Seats SET is_taken = 1, user_id = ? WHERE Seats_id = ?", (user_id, seat[0]))

    conn.commit()
    bot.send_message(message.chat.id, f"✅ Вы успешно забронировали место {seat_place} на рейс {flight_number}")


@bot.message_handler(commands=['My_Tickets'])
def show_tickets(message):
    telegram_id = message.from_user.id
    # Проверяем, залогинен ли пользователь
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    if not cur.fetchone():
        bot.send_message(message.chat.id, "⚠️ Вы не вошли в аккаунт.")
        return 

    # Достаём билеты + данные рейса
    cur.execute("SELECT user_id FROM Users WHERE telegram_id = ?", (telegram_id,))
    user_id = cur.fetchone()[0]
    cur.execute("""
        SELECT  
            t.user_name, 
            t.flight_number, 
            t.seat_place,
            f.departure_city,
            f.arrival_city,
            f.departure_time,
            f.arrival_time
        FROM Tickets t
        JOIN Flights f ON t.flight_number = f.flight_number
        WHERE t.user_id = ?
    """, (user_id,))
    
    tickets = cur.fetchall()

    if not tickets:
        bot.send_message(message.chat.id, "⚠️ У вас пока нет билетов.")
        return

    for user_name, flight_number, seat_place, dep_city, arr_city, dep_time, arr_time in tickets:
        text = (
            f"🎫 Билет: \n"
            f"👤 Пассажир: {user_name if user_name else '—'}\n"
            f"✈️ Рейс: {flight_number}\n"
            f"🛫 {dep_city} → 🛬 {arr_city}\n"
            f"⏰ Вылет: {dep_time}\n"
            f"⏱ Прилет: {arr_time}\n"
            f"💺 Место: {seat_place if seat_place else '❌ (ещё не выбрано)'}"
        )
        bot.send_message(message.chat.id, text)

    
if __name__ == '__main__':
    manager = DB_Manager(DATABASE)
    bot.infinity_polling()
