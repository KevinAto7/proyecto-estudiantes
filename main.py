import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="estudiantes_db",  
    user="postgres",
    password="admin"
)

cur = conn.cursor()
cur.execute("SELECT * FROM estudiantes;")

print("Listado de estudiantes:\n")
for fila in cur.fetchall():
    print(f"ID: {fila[0]} | Nombre: {fila[1]} | Edad: {fila[2]} | Carrera: {fila[3]}")

cur.close()
conn.close()
