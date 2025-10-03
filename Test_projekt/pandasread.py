import pandas as pd
import psycopg2

# CSV einlesen
df = pd.read_csv("students.csv")

# Verbindung zur PostgreSQL-Datenbank
conn = psycopg2.connect(
    dbname="test",
    user="postgres",
    password="tanja",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# Optional: Tabelle leeren
cur.execute("DELETE FROM student_dim")

# Laden der Daten
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO student_dim (student_id, name, study_program, semester)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (student_id) DO NOTHING;
    """, (row['student_id'], row['name'], row['study_program'], row['semester']))

# Speichern und schließen
conn.commit()
cur.close()
conn.close()
print("ETL-Prozess abgeschlossen ✅")