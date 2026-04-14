import sqlite3


class BookingDB:
    def __init__(self, db_file="bookings.db"):
        self.db_file = db_file
        self._create_tables()

    def _create_tables(self):
        with sqlite3.connect(self.db_file) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS clients 
                            (user_id INTEGER, time TEXT)""")
            conn.execute("""CREATE TABLE IF NOT EXISTS schedule 
                            (time TEXT PRIMARY KEY)""")

    def add_time_slot(self, time):
        try:
            with sqlite3.connect(self.db_file) as conn:
                conn.execute("INSERT INTO schedule (time) VALUES (?)", (time,))
        except sqlite3.IntegrityError:
            pass

    def remove_time_slot(self, time):
        with sqlite3.connect(self.db_file) as conn:
            conn.execute("DELETE FROM schedule WHERE time = ?", (time,))

    def get_free_slots(self):
        with sqlite3.connect(self.db_file) as conn:
            slots = conn.execute("SELECT time FROM schedule ORDER BY time").fetchall()
            return [slot[0] for slot in slots]

    def book_slot(self, user_id, time):
        with sqlite3.connect(self.db_file) as conn:

            conn.execute("DELETE FROM schedule WHERE time = ?", (time,))
            conn.execute(
                "INSERT INTO clients (user_id, time) VALUES (?, ?)", (user_id, time)
            )
