# -------------------------------
# 📘 تطبيق Flask لإدارة الموظفين والمتقاعدين
# -------------------------------

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

# 🔹 إنشاء تطبيق Flask
app = Flask(__name__)

# ---------------------------------------
# 🔹 دالة الاتصال بقاعدة البيانات SQLite
# ---------------------------------------
def get_db():
    conn = sqlite3.connect('database.db')  # اسم قاعدة البيانات
    conn.row_factory = sqlite3.Row         # لتسهيل قراءة النتائج
    return conn

# ---------------------------------------
# 🔹 إنشاء الجداول إذا لم تكن موجودة
# ---------------------------------------
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            position TEXT,
            date_added TEXT
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS retirees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            retirement_date TEXT,
            date_added TEXT
        )
    ''')
    conn.commit()
    conn.close()

# ---------------------------------------
# 🔹 الصفحة الرئيسية
# ---------------------------------------
@app.route('/')
def index():
    return render_template('index.html')

# ---------------------------------------
# 🔹 قسم الموظفين
# ---------------------------------------
@app.route('/employees')
def employees():
    conn = get_db()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()
    return render_template('employees.html', employees=employees)

@app.route('/add_employee', methods=['POST'])
def add_employee():
    name = request.form['name']
    age = request.form['age']
    position = request.form['position']

    conn = get_db()
    conn.execute('INSERT INTO employees (name, age, position, date_added) VALUES (?, ?, ?, ?)',
                 (name, age, position, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()
    return redirect(url_for('employees'))

@app.route('/delete_employee/<int:id>')
def delete_employee(id):
    conn = get_db()
    conn.execute('DELETE FROM employees WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('employees'))

@app.route('/update_employee/<int:id>', methods=['POST'])
def update_employee(id):
    name = request.form['name']
    age = request.form['age']
    position = request.form['position']

    conn = get_db()
    conn.execute('UPDATE employees SET name=?, age=?, position=? WHERE id=?',
                 (name, age, position, id))
    conn.commit()
    conn.close()
    return redirect(url_for('employees'))

# ---------------------------------------
# 🔹 قسم المتقاعدين
# ---------------------------------------
@app.route('/retirees')
def retirees():
    conn = get_db()
    retirees = conn.execute('SELECT * FROM retirees').fetchall()
    conn.close()
    return render_template('retirees.html', retirees=retirees)

@app.route('/add_retiree', methods=['POST'])
def add_retiree():
    name = request.form['name']
    age = request.form['age']
    retirement_date = request.form['retirement_date']

    conn = get_db()
    conn.execute('INSERT INTO retirees (name, age, retirement_date, date_added) VALUES (?, ?, ?, ?)',
                 (name, age, retirement_date, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()
    return redirect(url_for('retirees'))

@app.route('/delete_retiree/<int:id>')
def delete_retiree(id):
    conn = get_db()
    conn.execute('DELETE FROM retirees WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('retirees'))

@app.route('/update_retiree/<int:id>', methods=['POST'])
def update_retiree(id):
    name = request.form['name']
    age = request.form['age']
    retirement_date = request.form['retirement_date']

    conn = get_db()
    conn.execute('UPDATE retirees SET name=?, age=?, retirement_date=? WHERE id=?',
                 (name, age, retirement_date, id))
    conn.commit()
    conn.close()
    return redirect(url_for('retirees'))

# ---------------------------------------
# 🔹 تشغيل التطبيق
# ---------------------------------------
if __name__ == '__main__':
    init_db()             # إنشاء قاعدة البيانات والجداول أولاً
    app.run(debug=True)   # تشغيل الموقع