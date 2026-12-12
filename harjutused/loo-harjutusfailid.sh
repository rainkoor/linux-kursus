#!/bin/bash
# Loob kursuse harjutusfailid kataloogi ~/harjutus.
# Genereeritud: python3 tools/harjutusfailid.py (ära muuda käsitsi)
set -euo pipefail
mkdir -p ~/harjutus && cd ~/harjutus
cat > nimed.txt <<'EOF'
Mari
Jaan
Kati
Mati
Liis
Jaan
Toomas
Mari
Anna
Kati
Mari
Peeter
EOF
cat > numbrid.txt <<'EOF'
5
10
100
2
33
7
1000
21
EOF
cat > hinded.csv <<'EOF'
eesnimi,perenimi,ryhm,aine,hinne
Mari,Maasikas,IT24,Linux,5
Jaan,Tamm,IT24,Linux,4
Kati,Kask,IT24,Linux,3
Mati,Mets,IT25,Linux,5
Liis,Lepp,IT25,Linux,2
Mari,Maasikas,IT24,Võrgud,4
Jaan,Tamm,IT24,Võrgud,5
Kati,Kask,IT24,Võrgud,4
Mati,Mets,IT25,Võrgud,3
Liis,Lepp,IT25,Võrgud,5
EOF
cat > logi.txt <<'EOF'
2026-11-03 08:00:01 INFO  teenus kaivitus
2026-11-03 08:00:02 INFO  andmebaasiga uhendatud
2026-11-03 08:15:44 WARNING ketas on 81% tais
2026-11-03 09:02:10 ERROR ei saa kirjutada faili /var/lib/rakendus/puhver
2026-11-03 09:02:11 INFO  proovin uuesti
2026-11-03 09:02:12 error kirjutamine ebaonnestus teist korda
2026-11-03 10:30:00 INFO  varundus algas
2026-11-03 10:31:27 INFO  varundus lopetatud
2026-11-03 12:45:03 WARNING aeglane paring: 2,4 s
2026-11-03 13:00:00 INFO  login fail: kasutaja jtamm, vale parool
2026-11-03 13:00:05 INFO  kasutaja jtamm logis sisse
2026-11-03 16:59:59 ERROR uhendus andmebaasiga katkes
EOF
cat > tekst.txt <<'EOF'
# Haapsalu õppekooli serverite märkmed
# Read, mis algavad trellidega, on kommentaarid
server1    vana    Debian     12
server2    uus     Ubuntu     24.04
server3    vana    AlmaLinux  9
# NB! vana tähendab, et server ootab uuendust
server4    uus     Debian     13
server5    uus     AlmaLinux  10
Kontakt: it@oppekool.example, telefon 4471234
Paigaldatud 2023 ja 2025, järgmine uuendus 2027
Vana server viiakse üle uuele riistvarale
EOF
cat > juurdepaas.log <<'EOF'
10.0.83.121 - - [03/Nov/2026:08:12:01 +0200] "GET /index.html HTTP/1.1" 200 5120
10.0.83.134 - - [03/Nov/2026:08:12:45 +0200] "GET /tunniplaan.html HTTP/1.1" 200 8340
10.0.0.7 - - [03/Nov/2026:08:13:02 +0200] "GET /admin HTTP/1.1" 403 512
10.0.83.121 - - [03/Nov/2026:08:14:10 +0200] "GET /pildid/logo.png HTTP/1.1" 200 20480
10.0.83.155 - - [03/Nov/2026:08:15:33 +0200] "GET /kontakt.html HTTP/1.1" 200 3072
10.0.0.7 - - [03/Nov/2026:08:16:01 +0200] "GET /wp-login.php HTTP/1.1" 404 256
10.0.0.7 - - [03/Nov/2026:08:16:02 +0200] "GET /phpmyadmin HTTP/1.1" 404 256
10.0.0.7 - - [03/Nov/2026:08:16:03 +0200] "GET /.env HTTP/1.1" 404 256
10.0.83.134 - - [03/Nov/2026:08:20:17 +0200] "GET /index.html HTTP/1.1" 200 5120
10.0.83.188 - - [03/Nov/2026:09:01:44 +0200] "POST /login HTTP/1.1" 302 128
10.0.83.188 - - [03/Nov/2026:09:01:45 +0200] "GET /oppija/hinded HTTP/1.1" 200 9216
10.0.83.121 - - [03/Nov/2026:09:30:00 +0200] "GET /tunniplaan.html HTTP/1.1" 200 8340
172.16.5.2 - - [03/Nov/2026:10:05:12 +0200] "GET /index.html HTTP/1.1" 200 5120
172.16.5.2 - - [03/Nov/2026:10:05:13 +0200] "GET /uudised HTTP/1.1" 500 1024
10.0.83.155 - - [03/Nov/2026:10:44:51 +0200] "GET /tunniplaan.html HTTP/1.1" 200 8340
10.0.0.7 - - [03/Nov/2026:11:00:00 +0200] "GET /admin/config.php HTTP/1.1" 404 256
10.0.83.134 - - [03/Nov/2026:11:15:22 +0200] "GET /pildid/kool.jpg HTTP/1.1" 200 102400
10.0.83.188 - - [03/Nov/2026:12:02:09 +0200] "GET /oppija/tunniplaan HTTP/1.1" 200 7168
172.16.5.2 - - [03/Nov/2026:12:30:41 +0200] "GET /uudised HTTP/1.1" 500 1024
10.0.83.121 - - [03/Nov/2026:13:10:05 +0200] "GET /index.html HTTP/1.1" 200 5120
EOF
cat > serverid.txt <<'EOF'
localhost
127.0.0.1
EOF
cat > vana.conf <<'EOF'
# Veebirakenduse seadistus
port = 8080
logitase = info
andmebaas = /var/lib/rakendus/andmed.db
max_uhendusi = 50
EOF
cat > uus.conf <<'EOF'
# Veebirakenduse seadistus
port = 8443
logitase = info
andmebaas = /var/lib/rakendus/andmed.db
max_uhendusi = 200
tls = sees
EOF
cat > kasutajad.csv <<'EOF'
kasutajanimi,eesnimi,perenimi,grupp
mmaasikas,Mari,Maasikas,tarkvara
jtamm,Jaan,Tamm,tarkvara
kkask,Kati,Kask,turundus
EOF
ls -l
