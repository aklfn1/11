#Atvērt datubāzi dzīvnieki, izvadīt info par dzīvniekiem 
#(nosaukums_latviski, dzives vieta, muza ilgums )

import sqlite3

savienojums=sqlite3.connect("dzivnieki.db")
kursors=savienojums.cursor()

#Veido vaicājumu

kursors.execute("""

SELECT nosaukums_latviski, dzives_vieta, muza_ilgums_gados
FROM dzivnieki
ORDER BY muza_ilgums_gados DESC

""")

#Atlasītos datus pārnes uz sarakstu

saraksts=kursors.fetchall()
for ieraksts in saraksts:
    print(f"Nosaukums; {ieraksts[0]} \nDzīvesvieta; {ieraksts[1]}\nMūža ilgums; {ieraksts[2]}\n")