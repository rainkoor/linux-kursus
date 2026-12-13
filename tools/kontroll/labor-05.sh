# Laboritöö 5. Protsessid, teenused ja ajastamine (AlmaLinux)
# Käivita pärast punkti 6.6, enne koristamist (6.7).

pealkiri "3. Teenuste haldus"
kontroll "httpd on paigaldatud" rpm -q httpd
kontroll "httpd on lubatud ja töötab" lubatud_ja_aktiivne httpd

pealkiri "5. Oma teenus"
kontroll "/usr/local/bin/kettakontroll.sh on olemas ja käivitatav (755)" oigused_on /usr/local/bin/kettakontroll.sh 755
kontroll "kettakontroll.service on lubatud ja töötab" lubatud_ja_aktiivne kettakontroll
kontroll "Teenus töötab kasutajana nobody" bash -c '[[ "$(systemctl show -p User --value kettakontroll)" == nobody ]]'
kontroll "Restart=always on seatud systemctl edit abil (5.6)" \
    bash -c '[[ "$(systemctl show -p Restart --value kettakontroll)" == always && -n "$(systemctl show -p DropInPaths --value kettakontroll)" ]]'
kontroll "Teenus kirjutab logisse (journalctl -u kettakontroll)" \
    bash -c 'journalctl -u kettakontroll -n 5 --no-pager | grep -Eq "OK:|HOIATUS:"'

pealkiri "6. Ajastamine"
kontroll "Crontab'is ei ole enam uptime rida (6.2)" bash -c 'test -d /srv/varundus && ! crontab -l -u "'"$KASUTAJA"'" 2>/dev/null | grep -q uptime'
kontroll "/usr/local/bin/varundus.sh on käivitatav" test -x /usr/local/bin/varundus.sh
kontroll "varundus.timer on lubatud ja töötab" lubatud_ja_aktiivne varundus.timer
kontroll "Kataloogis /srv/varundus on vähemalt üks arhiiv" bash -c 'ls /srv/varundus/etc-*.tar.gz'
kontroll "Arhiiv on terve (tar -tzf)" bash -c 'tar -tzf "$(ls -t /srv/varundus/etc-*.tar.gz | head -1)" > /dev/null'
kontroll "Taimer käivitub iga päev kell 02:30 (6.6)" \
    bash -c 'systemctl show -p TimersCalendar --value varundus.timer | grep -Eq "02:30"'
