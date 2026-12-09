import sqlite3

#Savienojums ar datubāzi

savienojums=sqlite3.connect("skola.db")

#Izveidojam kursoru(objekts, ar kura palīdzību izpilda sql; structured query language komandas.) 
kursors=savienojums.cursor()

#Tabulas izveide

kursors.execute("""

CREATE TABLE IF NOT EXISTS skoleni 
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        vards TEXT NOT NULL,
        klase TEXT NOT NULL,
        vertejums INTEGER)


""")

#AUTOINCREMENT; Automātiski palielina id par +1,

#NOT NULL; nevar būt tukšs lauks

dati=[
    ("Jānis", "11", "9"),
    ("Anna", "11", "8")]

kursors.executemany(
    """
        INSERT INTO skoleni(vards, klase, vertejums)
        VALUES (?,?,?)

    """, dati)

# Pievieno ierakstus no saraksta dati.

# Jāsameklē visi ieraksti, kuriem vērtējums ir augstāks par 8.


kursors.execute(""" 

SELECT vards, klase, vertejums
FROM skoleni
WHERE vertejums>=8 /*nosacījums*/
ORDER BY vertejums DESC /*kārto, dilstošs*/

""")

rezultati=kursors.fetchall()
for ieraksts in rezultati:
    print(f"Vārds: {ieraksts[0]}, klase: {ieraksts[1]}, vērtējums: {ieraksts[2]}")


savienojums.commit() #Saglabā veiktās izmaiņas.
savienojums.close()

