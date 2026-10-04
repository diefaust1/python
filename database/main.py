import sqlite3 # Bibliothek für SQLite (in Python-Standard vorhanden)

# Verbindung mit der Datenbank
con = sqlite3.connect('terra.sqlite')

# SQL-Befehl ausführen
cursor = con.cursor()
SQLBefehl = '''
   SELECT Name, Einwohner
     FROM kontinent
'''
cursor.execute(SQLBefehl)


# Durchlaufen der Ergebnisse
row=cursor.fetchone()
while (row!=None):
  print(row[0], row[1])
  row = cursor.fetchone()

# Ende der Verarbeitung
cursor.close()