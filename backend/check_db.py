import sqlite3

conn = sqlite3.connect('proctoring.db')
c = conn.cursor()

# Show all tables
print('=== TABLES ===')
tables = c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
for row in tables:
    print(' -', row[0])

# Count records in each table
print('\n=== RECORD COUNTS ===')
for row in tables:
    count = c.execute(f"SELECT COUNT(*) FROM {row[0]}").fetchone()[0]
    print(f' - {row[0]}: {count} records')

# Show sessions
print('\n=== SESSIONS ===')
sessions = c.execute('SELECT session_id, exam_title, exam_type, status, created_at FROM sessions').fetchall()
if sessions:
    for row in sessions:
        print(f'  ID: {row[0][:8]}... | Title: {row[1]} | Type: {row[2]} | Status: {row[3]} | Created: {row[4]}')
else:
    print('  No sessions found.')

# Show students
print('\n=== STUDENTS ===')
students = c.execute('SELECT session_id, roll_no, status, started_at FROM students').fetchall()
if students:
    for row in students:
        print(f'  Session: {row[0][:8]}... | Roll: {row[1]} | Status: {row[2]} | Started: {row[3]}')
else:
    print('  No students found.')

# Show admins
print('\n=== ADMINS ===')
admins = c.execute('SELECT email, name, is_verified, created_at FROM admins').fetchall()
if admins:
    for row in admins:
        print(f'  Email: {row[0]} | Name: {row[1]} | Verified: {bool(row[2])} | Created: {row[3]}')
else:
    print('  No admins found.')

# Show face references
print('\n=== FACE REFERENCES ===')
faces = c.execute('SELECT session_id, created_at FROM session_faces').fetchall()
if faces:
    for row in faces:
        print(f'  Session: {row[0][:8]}... | Saved At: {row[1]}')
else:
    print('  No face references found.')

conn.close()
print('\nDone.')
