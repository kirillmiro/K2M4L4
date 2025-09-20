import sqlite3
from config import DATABASE

class DB_Manager:
    def __init__(self, database):
        self.database = database

    def create_tables(self):
        conn = sqlite3.connect(self.database, check_same_thread=False)
        with conn:
            # conn.execute("DROP TABLE IF EXISTS Flights")
            # conn.execute("DROP TABLE IF EXISTS Airplanes")
            # conn.execute("DROP TABLE IF EXISTS pilots")
            # conn.execute("DROP TABLE IF EXISTS Seats")
            # conn.execute("DROP TABLE IF EXISTS Users")
            # conn.execute("DROP TABLE IF EXISTS Tickets")

            conn.execute("""CREATE TABLE IF NOT EXISTS Flights (
                        Flights_id INTEGER PRIMARY KEY,
                        flight_number TEXT,
                        departure_city TEXT,
                        arrival_city TEXT,
                        departure_time TEXT,
                        arrival_time TEXT,
                        airplanes_id INTEGER,
                        pilots_id INTEGER,
                        FOREIGN KEY(airplanes_id) REFERENCES Airplanes(airplanes_id),
                        FOREIGN KEY(pilots_id) REFERENCES Pilots(pilots_id)
                        )""") 
            

            conn.execute("""CREATE TABLE IF NOT EXISTS Airplanes (
                        Airplanes_id INTEGER PRIMARY KEY, 
                        airplane_name VARCHAR,
                        airplane_year INTEGER,
                        airplane_mfr TEXT,
                        airplane_type TEXT,
                        airplane_status TEXT,
                        airplane_seats INTEGER
                        )""") 
            

            conn.execute("""CREATE TABLE IF NOT EXISTS Pilots (
                        Pilots_id INTEGER PRIMARY KEY, 
                        pilot_name TEXT,
                        pilot_flight_time INTEGER,
                        pilot_country TEXT,
                        pilot_birthdate DATE,
                        pilot_id INTEGER TEXT
                        )""") 
            

            conn.execute("""CREATE TABLE IF NOT EXISTS Users (
                        Users_id INTEGER PRIMARY KEY,
                        user_name TEXT,
                        user_year INTEGER,
                        telegram_id INTEGER,
                        user_id INTEGER
                        )""") 
            

            conn.execute("""CREATE TABLE IF NOT EXISTS Seats (
                        Seats_id INTEGER PRIMARY KEY,
                        Flights_id INTEGER,
                        seat_place VARCHAR,
                        seat_type VARCHAR,
                        is_taken INTEGER DEFAULT 0,
                        user_id INTEGER,
                        FOREIGN KEY(Flights_id) REFERENCES Flights(Flights_id)
                        )""")


            conn.execute("""CREATE TABLE IF NOT EXISTS Tickets (
                        Ticket_id INTEGER PRIMARY KEY,
                        flight_number TEXT,
                        seat_place VARCHAR,
                        user_id INTEGER,
                        user_name TEXT
                        )""")

            
            # flights = [
            #     (1, 'SU101', 'Москва', 'Таллин', '2025-09-01 08:00', '2025-09-01 09:30', 3, 1),
            #     (2, 'BT202', 'Рига', 'Лондон', '2025-09-01 10:00', '2025-09-01 12:45', 14, 22),
            #     (3, 'LH303', 'Берлин', 'Париж', '2025-09-01 14:15', '2025-09-01 15:45', 7, 2),
            #     (4, 'AF404', 'Париж', 'Нью-Йорк', '2025-09-01 16:00', '2025-09-01 23:00', 12, 18),
            #     (5, 'BA505', 'Лондон', 'Дубай', '2025-09-02 07:00', '2025-09-02 15:00', 18, 6),
            #     (6, 'SU606', 'Москва', 'Токио', '2025-09-02 09:30', '2025-09-02 22:30', 23, 11),
            #     (7, 'AY707', 'Хельсинки', 'Берлин', '2025-09-02 12:00', '2025-09-02 13:30', 21, 7),
            #     (8, 'KL808', 'Амстердам', 'Рига', '2025-09-02 14:30', '2025-09-02 16:30', 8, 8),
            #     (9, 'EK909', 'Дубай', 'Москва', '2025-09-02 18:00', '2025-09-02 23:30', 9, 9),
            #     (10, 'JL010', 'Токио', 'Лос-Анджелес', '2025-09-02 20:00', '2025-09-03 10:00', 10, 10),

            #     (11, 'AA111', 'Нью-Йорк', 'Майами', '2025-09-03 07:30', '2025-09-03 10:30', 11, 15),
            #     (12, 'DL212', 'Атланта', 'Чикаго', '2025-09-03 09:00', '2025-09-03 11:00', 15, 4),
            #     (13, 'FR313', 'Дублин', 'Берлин', '2025-09-03 11:30', '2025-09-03 14:00', 13, 5),
            #     (14, 'LX414', 'Женева', 'Рим', '2025-09-03 13:00', '2025-09-03 15:00', 19, 16),
            #     (15, 'AZ515', 'Рим', 'Мадрид', '2025-09-03 17:00', '2025-09-03 19:00', 22, 20),
            #     (16, 'IB616', 'Мадрид', 'Лиссабон', '2025-09-03 20:00', '2025-09-03 21:30', 25, 23),
            #     (17, 'SK717', 'Стокгольм', 'Осло', '2025-09-04 06:30', '2025-09-04 07:15', 1, 19),
            #     (18, 'DY818', 'Осло', 'Копенгаген', '2025-09-04 08:00', '2025-09-04 09:00', 5, 24),
            #     (19, 'TK919', 'Стамбул', 'Москва', '2025-09-04 10:00', '2025-09-04 13:00', 2, 21),
            #     (20, 'QR020', 'Доха', 'Сингапур', '2025-09-04 15:00', '2025-09-05 01:00', 24, 12),

            #     (21, 'SQ121', 'Сингапур', 'Токио', '2025-09-05 09:00', '2025-09-05 17:00', 17, 13),
            #     (22, 'NH222', 'Токио', 'Сеул', '2025-09-05 19:00', '2025-09-05 21:30', 6, 17),
            #     (23, 'KE323', 'Сеул', 'Пекин', '2025-09-05 22:00', '2025-09-05 23:45', 20, 14),
            #     (24, 'CA424', 'Пекин', 'Шанхай', '2025-09-06 07:00', '2025-09-06 09:00', 16, 3),
            #     (25, 'MU525', 'Шанхай', 'Гонконг', '2025-09-06 10:00', '2025-09-06 12:30', 4, 25),
            #     (26, 'CX626', 'Гонконг', 'Бангкок', '2025-09-06 14:00', '2025-09-06 16:30', 6, 1),
            #     (27, 'TG727', 'Бангкок', 'Куала-Лумпур', '2025-09-06 18:00', '2025-09-06 19:30', 7, 8),
            #     (28, 'MH828', 'Куала-Лумпур', 'Джакарта', '2025-09-06 20:00', '2025-09-06 22:00', 19, 6),
            #     (29, 'GA929', 'Джакарта', 'Сингапур', '2025-09-07 08:00', '2025-09-07 09:30', 18, 9),
            #     (30, 'VN030', 'Ханой', 'Хошимин', '2025-09-07 11:00', '2025-09-07 13:30', 14, 7),

            #     (31, 'QF131', 'Сидней', 'Мельбурн', '2025-09-07 08:00', '2025-09-07 09:30', 2, 4),
            #     (32, 'NZ232', 'Окленд', 'Сидней', '2025-09-07 10:00', '2025-09-07 13:00', 15, 15),
            #     (33, 'VA333', 'Брисбен', 'Перт', '2025-09-07 14:00', '2025-09-07 18:00', 22, 5),
            #     (34, 'FJ434', 'Нади', 'Окленд', '2025-09-07 19:00', '2025-09-07 22:00', 25, 2),
            #     (35, 'HA535', 'Гонолулу', 'Лос-Анджелес', '2025-09-07 23:00', '2025-09-08 07:00', 9, 10),
            #     (36, 'AC636', 'Торонто', 'Ванкувер', '2025-09-08 06:00', '2025-09-08 08:30', 12, 11),
            #     (37, 'WS737', 'Калгари', 'Торонто', '2025-09-08 09:30', '2025-09-08 14:30', 20, 12),
            #     (38, 'AM838', 'Мехико', 'Канкун', '2025-09-08 15:00', '2025-09-08 16:30', 17, 13),
            #     (39, 'LA939', 'Сантьяго', 'Лима', '2025-09-08 18:00', '2025-09-08 20:30', 23, 14),
            #     (40, 'AV040', 'Богота', 'Майами', '2025-09-08 21:00', '2025-09-09 02:00', 5, 19),

            #     (41, 'CM141', 'Панама', 'Мехико', '2025-09-09 07:00', '2025-09-09 09:30', 16, 20),
            #     (42, 'TA242', 'Сан-Сальвадор', 'Лос-Анджелес', '2025-09-09 10:00', '2025-09-09 14:30', 8, 21),
            #     (43, 'UX343', 'Мадрид', 'Нью-Йорк', '2025-09-09 16:00', '2025-09-09 23:00', 11, 22),
            #     (44, 'IB444', 'Барселона', 'Париж', '2025-09-09 18:00', '2025-09-09 20:00', 13, 23),
            #     (45, 'VY545', 'Барселона', 'Рим', '2025-09-09 21:00', '2025-09-09 23:00', 1, 24),
            #     (46, 'AZ646', 'Рим', 'Афины', '2025-09-10 06:00', '2025-09-10 08:00', 3, 25),
            #     (47, 'A3647', 'Афины', 'Стамбул', '2025-09-10 09:00', '2025-09-10 10:30', 4, 16),
            #     (48, 'TK748', 'Стамбул', 'Берлин', '2025-09-10 12:00', '2025-09-10 14:30', 6, 17),
            #     (49, 'LH849', 'Берлин', 'Франкфурт', '2025-09-10 15:00', '2025-09-10 15:45', 7, 18),
            #     (50, 'BA950', 'Лондон', 'Москва', '2025-09-10 17:00', '2025-09-10 22:00', 10, 19)
            # ]


            # for flight in flights:
            #     conn.execute("""
            #         INSERT INTO Flights 
            #         (Flights_id, flight_number, departure_city, arrival_city, departure_time, arrival_time, Airplanes_id, Pilots_id)
            #         VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            #     """, flight)


            # Seats = [
            #     (1, 'A001', 'у окна'),
            #     (1, 'A002', 'у окна'),
            #     (1, 'A003', 'у окна'),
            #     (1, 'A004', 'у окна'),
            #     (1, 'A005', 'у окна'),
            #     (1, 'A006', 'у окна'),
            #     (1, 'A007', 'у окна'),
            #     (1, 'A008', 'у окна'),
            #     (1, 'A009', 'у окна'),
            #     (1, 'A010', 'у окна'),
            #     (1, 'A011', 'у окна'),
            #     (1, 'A012', 'у окна'),
            #     (1, 'A013', 'у окна'),
            #     (1, 'A014', 'у окна'),
            #     (1, 'A015', 'у окна'),
            #     (1, 'A016', 'у окна'),
            #     (1, 'A017', 'у окна'),
            #     (1, 'A018', 'у окна'),
            #     (1, 'A019', 'у окна'),
            #     (1, 'A010', 'у окна'),
            #     (1, 'A021', 'у окна'),
            #     (1, 'A022', 'у окна'),
            #     (1, 'A023', 'у окна'),
            #     (1, 'A024', 'у окна'),

            #     (1, 'F001', 'у окна'),
            #     (1, 'F002', 'у окна'),
            #     (1, 'F003', 'у окна'),
            #     (1, 'F004', 'у окна'),
            #     (1, 'F005', 'у окна'),
            #     (1, 'F006', 'у окна'),
            #     (1, 'F007', 'у окна'),
            #     (1, 'F008', 'у окна'),
            #     (1, 'F009', 'у окна'),
            #     (1, 'F010', 'у окна'),
            #     (1, 'F011', 'у окна'),
            #     (1, 'F012', 'у окна'),
            #     (1, 'F013', 'у окна'),
            #     (1, 'F014', 'у окна'),
            #     (1, 'F015', 'у окна'),
            #     (1, 'F016', 'у окна'),
            #     (1, 'F017', 'у окна'),
            #     (1, 'F018', 'у окна'),
            #     (1, 'F019', 'у окна'),
            #     (1, 'F010', 'у окна'),
            #     (1, 'F021', 'у окна'),
            #     (1, 'F022', 'у окна'),
            #     (1, 'F023', 'у окна'),
            #     (1, 'F024', 'у окна'),

            #     (1, 'C001', 'в проходе'),
            #     (1, 'C002', 'в проходе'),
            #     (1, 'C003', 'в проходе'),
            #     (1, 'C004', 'в проходе'),
            #     (1, 'C005', 'в проходе'),
            #     (1, 'C006', 'в проходе'),
            #     (1, 'C007', 'в проходе'),
            #     (1, 'C008', 'в проходе'),
            #     (1, 'C009', 'в проходе'),
            #     (1, 'C010', 'в проходе'),
            #     (1, 'C011', 'в проходе'),
            #     (1, 'C012', 'в проходе'),
            #     (1, 'C013', 'в проходе'),
            #     (1, 'C014', 'в проходе'),
            #     (1, 'C015', 'в проходе'),
            #     (1, 'C016', 'в проходе'),
            #     (1, 'C017', 'в проходе'),
            #     (1, 'C018', 'в проходе'),
            #     (1, 'C019', 'в проходе'),
            #     (1, 'C010', 'в проходе'),
            #     (1, 'C021', 'в проходе'),
            #     (1, 'C022', 'в проходе'),
            #     (1, 'C023', 'в проходе'),
            #     (1, 'C024', 'в проходе'),

            #     (1, 'D001', 'в проходе'),
            #     (1, 'D002', 'в проходе'),
            #     (1, 'D003', 'в проходе'),
            #     (1, 'D004', 'в проходе'),
            #     (1, 'D005', 'в проходе'),
            #     (1, 'D006', 'в проходе'),
            #     (1, 'D007', 'в проходе'),
            #     (1, 'D008', 'в проходе'),
            #     (1, 'D009', 'в проходе'),
            #     (1, 'D010', 'в проходе'),
            #     (1, 'D011', 'в проходе'),
            #     (1, 'D012', 'в проходе'),
            #     (1, 'D013', 'в проходе'),
            #     (1, 'D014', 'в проходе'),
            #     (1, 'D015', 'в проходе'),
            #     (1, 'D016', 'в проходе'),
            #     (1, 'D017', 'в проходе'),
            #     (1, 'D018', 'в проходе'),
            #     (1, 'D019', 'в проходе'),
            #     (1, 'D010', 'в проходе'),
            #     (1, 'D021', 'в проходе'),
            #     (1, 'D022', 'в проходе'),
            #     (1, 'D023', 'в проходе'),
            #     (1, 'D024', 'в проходе'),


            #     (2, 'A001', 'у окна'),
            #     (2, 'A002', 'у окна'),

            #     (2, 'F001', 'у окна'),
            #     (2, 'F002', 'у окна'),

            #     (2, 'C001', 'в проходе'),
            #     (2, 'C002', 'в проходе'),

            #     (2, 'D001', 'в проходе'),
            #     (2, 'D002', 'в проходе'),

            # ]


            # for Seat in Seats:
            #     conn.execute("""
            #         INSERT INTO Seats 
            #         (Flights_id, seat_place, seat_type)
            #         VALUES (?, ?, ?)
            #     """, Seat)


            # airplanes = [
            #     {"name":"Airbus A320", "year":1988, "mfr":"Airbus (Франция/Европа)", "type":"Пассажирский", "seats":150, "status":"active"},
            #     {"name":"Boeing 737",  "year":1967, "mfr":"Boeing (США)", "type":"Пассажирский", "seats":110, "status":"active"},
            #     {"name":"Sukhoi SSJ100", "year":2008, "mfr":"Sukhoi (Россия)", "type":"Пассажирский", "seats":98, "status":"active"},
            #     {"name":"Cessna Citation II", "year":1984, "mfr":"Cessna (США)", "type":"Бизнес-джет", "seats":6, "status":"active"},
            #     {"name":"Cessna Citation V", "year":1989, "mfr":"Cessna (США)", "type":"Бизнес-джет", "seats":8, "status":"active"},
            #     {"name":"Boeing 787-9", "year":2014, "mfr":"Boeing (США)", "type":"Пассажирский", "seats":296, "status":"active"},
            #     {"name":"Airbus A350-900", "year":2013, "mfr":"Airbus (Франция/Европа)", "type":"Пассажирский", "seats":315, "status":"active"},
            #     {"name":"Boeing 777-200", "year":1994, "mfr":"Boeing (США)", "type":"Пассажирский", "seats":314, "status":"active"},
            #     {"name":"Boeing 767-300", "year":1986, "mfr":"Boeing (США)", "type":"Пассажирский", "seats":218, "status":"active"},
            #     {"name":"Airbus A330-300", "year":1992, "mfr":"Airbus (Франция/Европа)", "type":"Пассажирский", "seats":277, "status":"active"},
            #     {"name":"Embraer E195", "year":2004, "mfr":"Embraer (Бразилия)", "type":"Пассажирский", "seats":118, "status":"active"},
            #     {"name":"Bombardier CRJ900", "year":2001, "mfr":"Bombardier (Канада)", "type":"Пассажирский", "seats":90, "status":"active"},
            #     {"name":"Embraer Phenom 300", "year":2009, "mfr":"Embraer (Бразилия)", "type":"Бизнес-джет", "seats":6, "status":"active"},
            #     {"name":"Bombardier Learjet 75", "year":2013, "mfr":"Bombardier (Канада)", "type":"Бизнес-джет", "seats":8, "status":"active"},
            #     {"name":"Gulfstream G550", "year":2003, "mfr":"Gulfstream (США)", "type":"Бизнес-джет", "seats":14, "status":"active"},
            #     {"name":"Dassault Falcon 2000", "year":1993, "mfr":"Dassault (Франция)", "type":"Бизнес-джет", "seats":10, "status":"active"},
            #     {"name":"Pilatus PC-12", "year":1994, "mfr":"Pilatus (Швейцария)", "type":"Бизнес-джет", "seats":9, "status":"active"},
            #     {"name":"Beechcraft King Air 350", "year":2001, "mfr":"Beechcraft (США)", "type":"Бизнес-джет", "seats":9, "status":"active"},
            #     {"name":"Cirrus Vision Jet", "year":2008, "mfr":"Cirrus (США)", "type":"Бизнес-джет", "seats":5, "status":"active"},
            #     {"name":"HondaJet Elite", "year":2018, "mfr":"Honda (Япония)", "type":"Бизнес-джет", "seats":6, "status":"active"},
            #     {"name":"Embraer Legacy 600", "year":2002, "mfr":"Embraer (Бразилия)", "type":"Бизнес-джет", "seats":13, "status":"active"},
            #     {"name":"Bombardier Challenger 350", "year":2014, "mfr":"Bombardier (Канада)", "type":"Бизнес-джет", "seats":10, "status":"active"},
            #     {"name":"Gulfstream G650", "year":2008, "mfr":"Gulfstream (США)", "type":"Бизнес-джет", "seats":18, "status":"active"},
            #     {"name":"Dassault Falcon 7X", "year":2005, "mfr":"Dassault (Франция)", "type":"Бизнес-джет", "seats":12, "status":"active"},
            #     {"name":"Embraer Praetor 600", "year":2019, "mfr":"Embraer (Бразилия)", "type":"Бизнес-джет", "seats":12, "status":"active"}
            # ]

            # for plane in airplanes:
            #     conn.execute("""
            #         INSERT INTO Airplanes (airplane_name, airplane_year, airplane_mfr, airplane_type, airplane_seats, airplane_status)
            #         VALUES (?, ?, ?, ?, ?, ?)
            #     """, (plane["name"], plane["year"], plane["mfr"], plane["type"], plane["seats"], plane["status"]))


            # pilots = [
            #     {"name":"Иван Иванов", "flight_time":3500, "pid":1111, "country":"Россия", "birthdate":"1975-03-12"},
            #     {"name":"John Smith", "flight_time":4200, "pid":1112, "country":"США", "birthdate":"1972-06-20"},
            #     {"name":"Sergio Costa", "flight_time":2800, "pid":1113, "country":"Бразилия", "birthdate":"1980-01-15"},
            #     {"name":"Dmitry Smirnov", "flight_time":5000, "pid":1114, "country":"Россия", "birthdate":"1968-11-03"},
            #     {"name":"Nicolas Dupont", "flight_time":3100, "pid":1115, "country":"Франция", "birthdate":"1978-05-09"},
            #     {"name":"Andrey Morozov", "flight_time":2700, "pid":1116, "country":"Россия", "birthdate":"1982-02-17"},
            #     {"name":"Vladimir Popov", "flight_time":4300, "pid":1117, "country":"Россия", "birthdate":"1970-07-30"},
            #     {"name":"Paul Lebedev", "flight_time":3800, "pid":1118, "country":"Канада", "birthdate":"1976-09-25"},
            #     {"name":"Michael Kovalev", "flight_time":2900, "pid":1119, "country":"США", "birthdate":"1981-12-12"},
            #     {"name":"Konstantin Fedorov", "flight_time":4600, "pid":1120, "country":"Россия", "birthdate":"1969-04-05"},
            #     {"name":"Eugene Vasiliev", "flight_time":3200, "pid":1121, "country":"Канада", "birthdate":"1977-08-18"},
            #     {"name":"Anatoly Nikitin", "flight_time":4100, "pid":1122, "country":"Россия", "birthdate":"1971-03-28"},
            #     {"name":"Victor Golubev", "flight_time":3400, "pid":1123, "country":"Бразилия", "birthdate":"1979-10-14"},
            #     {"name":"Yuri Orlov", "flight_time":3700, "pid":1124, "country":"Россия", "birthdate":"1974-06-01"},
            #     {"name":"Oleg Semenov", "flight_time":3900, "pid":1125, "country":"Франция", "birthdate":"1973-01-22"},
            #     {"name":"Roman Titov", "flight_time":3600, "pid":1126, "country":"Россия", "birthdate":"1976-11-11"},
            #     {"name":"Igor Belyaev", "flight_time":3300, "pid":1127, "country":"США", "birthdate":"1980-05-05"},
            #     {"name":"Alexander Denisov", "flight_time":4000, "pid":1128, "country":"Россия", "birthdate":"1972-02-20"},
            #     {"name":"Stanislav Borisov", "flight_time":3500, "pid":1129, "country":"Япония", "birthdate":"1975-07-07"},
            #     {"name":"Denis Grigorev", "flight_time":3800, "pid":1130, "country":"Россия", "birthdate":"1976-12-19"},
            #     {"name":"Fedor Zakharov", "flight_time":4200, "pid":1131, "country":"Бразилия", "birthdate":"1971-09-02"},
            #     {"name":"Valery Kuzmin", "flight_time":3100, "pid":1132, "country":"Франция", "birthdate":"1978-03-14"},
            #     {"name":"Leonid Mikhailov", "flight_time":3000, "pid":1133, "country":"Россия", "birthdate":"1981-08-30"},
            #     {"name":"Arthur Saveliev", "flight_time":4400, "pid":1134, "country":"Канада", "birthdate":"1969-12-25"},
            #     {"name":"Gregory Ivanov", "flight_time":3900, "pid":1135, "country":"США", "birthdate":"1973-05-17"}
            # ]


            # for pilot in pilots:
            #     conn.execute("""
            #         INSERT INTO Pilots (pilot_name, pilot_flight_time, pilot_id, pilot_country, pilot_birthdate)
            #         VALUES (?, ?, ?, ?, ?)
            #     """, (pilot["name"], pilot["flight_time"], pilot["pid"], pilot["country"], pilot["birthdate"]))
            conn.commit()


    def get_user_tickets(self, telegram_id):
        conn = sqlite3.connect(self.database, check_same_thread=False)
        cur = conn.cursor()
        cur.execute("""
        SELECT 
            t.Ticket_id,
            t.user_name,
            t.flight_number,
            t.seat_place,
            f.departure_time,
            f.arrival_time,
            f.departure_city,
            f.arrival_city
        FROM Tickets t
        JOIN Flights f ON t.flight_number = f.flight_number
        WHERE t.telegram_id = ?
        """, (telegram_id,))
        result = cur.fetchall()
        conn.close()
        return result


    def __executemany(self, sql, data):
        conn = sqlite3.connect(self.database, check_same_thread=False)
        with conn:
            conn.executemany(sql, data)
            conn.commit()
    
    def __select_data(self, sql, data = tuple()):
        conn = sqlite3.connect(self.database, check_same_thread=False)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()
            
if __name__ == '__main__':
    manager = DB_Manager(DATABASE)
    manager.create_tables()
