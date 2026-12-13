# Laboritöö 9. Varundus ja taastamine (Debian, varundatav masin)
# Käivita Debianis pärast 5. osa (varuserverit kontrollitakse SSH kaudu).

pealkiri "0. Ettevalmistus"
kontroll "Kataloogis /srv/andmed/opetajad on vähemalt 50 dokumenti" bash -c '(( $(ls /srv/andmed/opetajad | wc -l) >= 50 ))'
kontroll "/srv/andmed/raamatupidamine õigused 750" oigused_on /srv/andmed/raamatupidamine 750
kontroll "Varunduse SSH-võti /root/.ssh/varu_ed25519 on olemas" test -s /root/.ssh/varu_ed25519
kontroll "/root/.ssh/config sisaldab hosti varuserver" grep -Eq '^Host +varuserver' /root/.ssh/config
kontroll "Ühendus varuserverisse töötab võtmega (ssh varuserver)" timeout 15 ssh -o BatchMode=yes varuserver true
kontroll "restic ja acl on paigaldatud" bash -c 'command -v restic && command -v getfacl'

pealkiri "1. ACL ja tar"
kontroll "Failil eelarve.txt on ACL kasutajale $KASUTAJA" bash -c "getfacl -p /srv/andmed/raamatupidamine/eelarve.txt | grep -q '^user:$KASUTAJA:r'"
kontroll "Kataloogis /varu on tar-arhiive" bash -c 'find /varu -name "*.tar*" | grep -q .'

pealkiri "4. Varundusskript ja taimer"
kontroll "/usr/local/sbin/varunda-andmed õigused 700" oigused_on /usr/local/sbin/varunda-andmed 700
kontroll "varundus.timer on lubatud ja töötab" lubatud_ja_aktiivne varundus.timer
kontroll "Taimer käivitub iga päev kell 02:30" bash -c 'systemctl show -p TimersCalendar --value varundus.timer | grep -q "02:30"'
kontroll "Taimeril on Persistent=true" bash -c '[[ "$(systemctl show -p Persistent --value varundus.timer)" == yes ]]'
kontroll "varundus.service-l on OnFailure=varundus-viga.service" bash -c 'systemctl show -p OnFailure --value varundus.service | grep -q varundus-viga.service'
kontroll "Varuserveris on arhiivid kataloogis /varu/igaoine" timeout 15 ssh -o BatchMode=yes varuserver 'ls /varu/igaoine/*.tar.gz'

pealkiri "5. restic"
kontroll "/root/.restic-parool õigused 600" oigused_on /root/.restic-parool 600
kontroll "Kohalikus hoidlas /varu/restic on vähemalt 2 hetktõmmist" \
    bash -c '(( $(restic -r /varu/restic --password-file /root/.restic-parool snapshots --json | grep -o "\"id\"" | wc -l) >= 2 ))'
kontroll "Varuserveri hoidla sftp:varuserver:/varu/restic-debian1 on terve (restic check)" \
    timeout 120 restic -r sftp:varuserver:/varu/restic-debian1 --password-file /root/.restic-parool check
