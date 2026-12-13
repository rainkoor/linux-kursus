#!/bin/bash
# Laboritöö 8. Kettad, failisüsteemid ja LVM (AlmaLinux)
# Käivita pärast 7. osa koristamist (8.-10. osa ei kontrollita).
# Kasutus: sudo bash labor-08.sh
# Genereeritud: tools/kontrollskriptid.py (allikas tools/kontroll/)
set -uo pipefail

if [[ $EUID -ne 0 ]]; then
    echo "Käivita juurkasutajana: sudo bash $0" >&2
    exit 2
fi

oige=0
kokku=0
KASUTAJA="${SUDO_USER:-root}"
KODU="$(getent passwd "$KASUTAJA" | cut -d: -f6)"

kontroll() {
    # kontroll "kirjeldus" käsk [argumendid...]
    local kirjeldus="$1"
    shift
    kokku=$((kokku + 1))
    if "$@" &>/dev/null; then
        printf '  OK    %s\n' "$kirjeldus"
        oige=$((oige + 1))
    else
        printf '  VIGA  %s\n' "$kirjeldus"
    fi
}
pealkiri() { printf '\n%s\n' "$1"; }
lopp() {
    printf '\nTulemus: %d/%d kontrolli korras.\n' "$oige" "$kokku"
    if (( oige < kokku )); then
        echo "VIGA-ridade juures vaata uuesti laboritöö vastavat osa. Kontroll ei hinda aruannet ega sinu selgitusi."
    fi
}

on_grupis()  { id -nG "$1" 2>/dev/null | tr ' ' '\n' | grep -qx "$2"; }
omanik_on()  { [[ "$(stat -c '%U:%G' "$1" 2>/dev/null)" == "$2" ]]; }
oigused_on() { [[ "$(stat -c '%a' "$1" 2>/dev/null)" == "$2" ]]; }
lubatud_ja_aktiivne() { systemctl is-enabled "$1" && systemctl is-active "$1"; }
sshd_seade() { sshd -T 2>/dev/null | grep -qix "$1"; }

echo "Laboritöö 8 kontroll: $(hostname) $(date '+%F %T')"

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
lopp
