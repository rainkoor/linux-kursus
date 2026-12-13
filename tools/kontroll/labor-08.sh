# Laboritöö 8. Kettad, failisüsteemid ja LVM (AlmaLinux)
# Käivita pärast 7. osa koristamist (8.-10. osa ei kontrollita).

pealkiri "3. Püsiv haakimine"
kontroll "fstab on korras (findmnt --verify)" findmnt --verify
kontroll "fstab-i varukoopia /etc/fstab.varu on olemas" test -f /etc/fstab.varu
kontroll "sdb partitsioonide read on fstab-ist eemaldatud (5.6)" bash -c 'grep -q vg_andmed /etc/fstab && ! grep -Ev "^\s*#" /etc/fstab | grep -Eq "/mnt/andmed|/srv/arhiiv"'

pealkiri "4. Saaleala"
kontroll "/swapfile õigused 600" oigused_on /swapfile 600
kontroll "Saalefail on kasutusel" bash -c 'swapon --show=NAME --noheadings | grep -qx /swapfile'
kontroll "Saalefail on failis /etc/fstab" grep -Eq '^/swapfile[[:space:]]+none[[:space:]]+swap' /etc/fstab

pealkiri "5. LVM"
kontroll "Köitegrupp vg_andmed on olemas" vgs vg_andmed
kontroll "vg_andmed koosneb kahest kettast (sdc ja sdb, 5.7)" bash -c '[[ $(vgs --noheadings -o pv_count vg_andmed | tr -d " ") -ge 2 ]]'
kontroll "lv_veeb on XFS ja haagitud kataloogi /srv/veeb" bash -c '[[ "$(findmnt -no FSTYPE /srv/veeb)" == xfs && "$(findmnt -no SOURCE /srv/veeb)" == *vg_andmed-lv_veeb ]]'
kontroll "lv_db on ext4 ja haagitud kataloogi /srv/db" bash -c '[[ "$(findmnt -no FSTYPE /srv/db)" == ext4 && "$(findmnt -no SOURCE /srv/db)" == *vg_andmed-lv_db ]]'
kontroll "lv_veeb on suurendatud (vähemalt 1,4 GiB, 5.4)" \
    bash -c '(( $(lvs --noheadings --units m --nosuffix -o lv_size vg_andmed/lv_veeb | tr -d " " | cut -d. -f1) >= 1400 ))'
kontroll "lv_db on suurendatud teisele kettale (vähemalt 3 GiB, 5.7)" \
    bash -c '(( $(lvs --noheadings --units m --nosuffix -o lv_size vg_andmed/lv_db | tr -d " " | cut -d. -f1) >= 3000 ))'
kontroll "Köited on failis /etc/fstab valikuga nofail" bash -c 'grep -E "vg_andmed/lv_(veeb|db)" /etc/fstab | grep -c nofail | grep -qx 2'
kontroll "Hetktõmmis lv_db_snap on eemaldatud (5.9)" bash -c 'vgs vg_andmed && ! lvs vg_andmed/lv_db_snap'
kontroll "Fail /srv/db/andmed.txt on taastatud" grep -q "Oluline andmebaas" /srv/db/andmed.txt

pealkiri "7. LUKS"
kontroll "LUKS-i päise varukoopia /root/salajane-header.img on olemas" test -s /root/salajane-header.img
kontroll "Harjutusfail /var/tmp/salajane.img on koristatud" bash -c '[[ -s /root/salajane-header.img && ! -e /var/tmp/salajane.img ]]'
