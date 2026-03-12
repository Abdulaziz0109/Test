import sqlite3
import os

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend', 'data', 'database.sqlite')
if not os.path.exists(db_path):
    db_path = os.path.join('data', 'database.sqlite')

print("DB:", db_path)
db = sqlite3.connect(db_path)
db.execute(
    "UPDATE users SET role=?, full_name=? WHERE phone=?",
    ('admin,boshliq,iqtisodchi,director,teacher', 'Abdulaziz (Admin)', '+998901234567')
)
db.commit()
r = db.execute("SELECT id, full_name, phone, role FROM users WHERE phone=?", ('+998901234567',)).fetchone()
print("OK:", r if r else "TOPILMADI")
db.close()
