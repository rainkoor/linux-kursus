<!-- navigatsioon -->
[← Käskude loend](kasud.md) · [Sisukord](../../README.md#sisukord) · [Harjutusfailid →](harjutusfailid.md)
<!-- /navigatsioon -->

# Spikker: moodulite kokkuvõtted

Kõigi moodulite kokkuvõtte tabelid ühel lehel - kordamiseks ja eksamiks valmistumiseks. Prindi või salvesta PDF-ina lehe ülaosas oleva nupuga; iga moodul algab printimisel uuelt lehelt. Tabelid tulevad moodulite teooria jaotisest **Kokkuvõte**; selgitused ja näited on moodulis endas.

Käskude tähestikuline loend on lisas [Käskude loend](kasud.md).

<div class="spikker" markdown>

<h2 class="spikker-osa">Põhiosa</h2>

### [Moodul 1. Linux ja käsurida](../moodul-01-sissejuhatus/index.md)

| Käsk | Tegevus |
|---|---|
| `ssh kasutaja@aadress` | Ühendu serveriga |
| `pwd` | Näita praegust kataloogi |
| `ls -la` | Loetle kataloogi sisu koos peidetud failidega |
| `cd tee` | Liigu kataloogi |
| `mkdir -p tee` | Loo kataloog (koos vahekataloogidega) |
| `touch fail` | Loo tühi fail |
| `cp -r allikas siht` | Kopeeri |
| `mv allikas siht` | Teisalda või nimeta ümber |
| `lscpu`, `free -h`, `lsblk` | Riistvara: protsessor, mälu, kettad |
| `sha256sum fail` | Faili kontrollsumma |
| `rm -r tee` | Kustuta (jäädavalt!) |
| `cat`, `less`, `head`, `tail` | Vaata faili sisu |
| `file fail` | Näita faili tüüpi |
| `man käsk`, `käsk --help`, `tldr käsk` | Leia abi |
| `history` | Näita käsuajalugu |
| `cat /etc/os-release` | Näita distro versiooni |

### [Moodul 2. Failid, tekst ja torud](../moodul-02-failid-tekst-torud/index.md)

| Käsk või tähis | Tegevus |
|---|---|
| `nano`, `vim` | Tekstiredaktorid |
| `>`, `>>`, `2>`, `&>` | Väljundi ja veateadete ümbersuunamine |
| `\|` | Toru: väljund järgmise käsu sisendiks |
| `tee` | Väljund nii ekraanile kui ka faili |
| `grep` | Otsi mustrit sisaldavaid ridu |
| `sort`, `uniq -c` | Sorteeri, loenda kordused |
| `wc -l` | Loenda read |
| `cut -d: -f1` | Eralda väljad |
| `tr` | Asenda märke |
| `awk '{print $1}'` | Eralda tühikutega eraldatud väljad |
| `sed 's/a/b/g'` | Asenda teksti |
| `find` | Otsi faile |
| `ln -s` | Loo sümbolviit |
| `tar -czf` / `tar -xzf` | Loo arhiiv / paki lahti |
| `zcat`, `zgrep` | Loe pakitud faile |
| `diff -u`, `patch` | Failide võrdlemine ja paigad |
| `find … -print0 \| xargs -0 käsk` | Väljund argumentideks |
| `mc`, `mcedit` | Failihaldur Midnight Commander ja selle redaktor |

### [Moodul 3. Kasutajad, grupid ja õigused](../moodul-03-kasutajad-oigused/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `/etc/passwd`, `/etc/shadow`, `/etc/group` | Kasutajad, paroolid, grupid |
| `id`, `groups`, `who`, `last` | Kasutajate info |
| `sudo käsk`, `sudo -i` | Käivita halduriõigustes |
| `visudo` | Muuda sudo reegleid turvaliselt |
| `useradd -m -s /bin/bash`, `passwd` | Loo kasutaja, määra parool |
| `usermod -aG grupp kasutaja` | Lisa kasutaja gruppi |
| `userdel -r` | Kustuta kasutaja koos kodukataloogiga |
| `groupadd`, `gpasswd -d`, `groupdel` | Gruppide haldus |
| `chmod 640`, `chmod g+w` | Muuda õigusi |
| `chown kasutaja:grupp` | Muuda omanikku ja gruppi |
| `umask` | Uute failide vaikimisi õigused |
| `chmod 2770`, `chmod 1777` | SGID, sticky bit |
| `setfacl`, `getfacl` | ACL-id |
| `/etc/skel`, `/etc/login.defs` | Uue kasutaja vaikeseaded |
| `/etc/pam.d/`, `pwquality.conf`, `faillock` | PAM, paroolinõuded, lukustamine |
| `localectl`, `locale`, `dpkg-reconfigure locales` | Lokaat ja klaviatuur |

### [Moodul 4. Tarkvara ja pakihaldus](../moodul-04-pakihaldus/index.md)

| Tegevus | Debian / Ubuntu | AlmaLinux |
|---|---|---|
| Uuenda süsteem | `sudo apt update && sudo apt upgrade` | `sudo dnf upgrade` |
| Otsi | `apt search` | `dnf search` |
| Paigalda | `sudo apt install` | `sudo dnf install` |
| Eemalda | `sudo apt remove` / `purge` | `sudo dnf remove` |
| Faili pakett | `dpkg -S` | `rpm -qf`, `dnf provides` |
| Paketi failid | `dpkg -L` | `rpm -ql` |
| Lisahoidla | PPA, backports | `dnf install epel-release` |
| Kompileerimine | `./configure && make && sudo make install` | sama |
| Väljalaske uuendus | `apt full-upgrade` uute hoidlatega / `do-release-upgrade` | `leapp preupgrade`, `leapp upgrade` |

### [Moodul 5. Protsessid, teenused ja systemd](../moodul-05-protsessid-teenused/index.md)

| Käsk | Tegevus |
|---|---|
| `ps aux`, `ps -ef` | Kõik protsessid |
| `pgrep`, `pstree` | Otsi protsesse, näita puud |
| `top`, `htop` | Protsessid reaalajas |
| `kill`, `kill -9`, `pkill`, `killall` | Saada signaale |
| `käsk &`, Ctrl+Z, `jobs`, `bg`, `fg` | Taustatööd |
| `nohup`, `tmux`, `screen` | Seansist sõltumatu töö; `tmux attach` ühendab tagasi |
| `nice`, `renice` | Prioriteet |
| `systemctl start/stop/restart/reload` | Teenuse haldus praegu |
| `systemctl enable/disable` | Automaatne käivitus |
| `systemctl status`, `--failed` | Teenuste olek |
| `systemctl edit`, `daemon-reload` | Üksuste muutmine |
| `journalctl -u teenus -f` | Teenuse logid |
| `crontab -e` | Ajasta käsk |
| `systemctl list-timers` | Taimerid |
| `at`, `atq`, `atrm` | Ühekordne ajastamine |
| `ulimit`, `/etc/security/limits.conf` | Kasutajate ressursipiirangud |
| `systemctl set-property`, `MemoryMax=`, `CPUQuota=`, `systemd-cgtop` | Teenuste ressursipiirangud |

### [Moodul 6. Bashi skriptimine ja Git](../moodul-06-bash/index.md)

| Konstruktsioon | Näide |
|---|---|
| Shebang | `#!/bin/bash` |
| Muutuja | `nimi="Mari"`, `"$nimi"`, `"${nimi}"` |
| Käskude asendus | `tana=$(date +%F)` |
| Aritmeetika | `$((a + b))` |
| Argumendid | `$1`, `$#`, `"$@"`, `${1:-vaikimisi}` |
| Väljumiskood | `$?`, `exit 1`, `käsk && ...`, `käsk \|\| ...` |
| Tingimus | `if [ -f "$f" ]; then ... fi`, `[[ "$a" =~ regex ]]` |
| Valik | `case "$1" in a) ... ;; *) ... ;; esac` |
| Tsükkel | `for f in *.txt; do ... done`, `while ...; do ... done` |
| Faili lugemine | `while IFS= read -r rida; do ... done < fail` |
| Sisend | `read -r -p "Küsimus: " vastus` |
| Funktsioon | `nimi() { local x="$1"; ... }` |
| Töökindlus | `set -euo pipefail`, `trap '...' EXIT`, `shellcheck` |
| Silumine | `bash -x skript.sh` |
| Git | `git init`, `add`, `commit -m`, `status`, `log --oneline`, `diff` |
| Giti harud ja kaughoidla | `git switch -c`, `merge`, `remote add`, `push`, `pull`, `clone` |

### [Moodul 7. Võrk, SSH ja tulemüür](../moodul-07-vork-ssh/index.md)

| Käsk | Tegevus |
|---|---|
| `ip -br a`, `ip r` | Aadressid, marsruudid |
| `netplan try` / `nmcli` / `/etc/network/interfaces` | Püsiv võrguseadistus |
| `resolvectl status`, `/etc/resolv.conf`, `/etc/hosts` | Nimelahendus |
| `dig`, `getent hosts` | DNS-i diagnostika |
| `ss -tulpn` | Kuulavad pordid |
| `ping`, `tracepath`, `curl`, `nc -zv` | Ühenduvuse kontroll |
| `ssh-keygen -t ed25519`, `ssh-copy-id` | SSH-võtmed |
| `~/.ssh/config` | SSH kliendi seadistus |
| `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`, `ssh-keygen -R`, `~/.ssh/known_hosts` | Hostivõtme sõrmejälg ja tuntud serverid |
| `ssh-keygen -A` | Uued hostivõtmed (kloonitud masinas) |
| `/etc/ssh/sshd_config.d/`, `sshd -t` | SSH-serveri seadistus |
| `scp`, `rsync -av` | Failide kopeerimine |
| `ufw`, `firewall-cmd`, `nft` | Tulemüür |
| `timedatectl`, `chronyc sources`, `chronyc tracking` | Kellaaeg ja NTP |
| `ssh -J`, `ProxyJump` | Hüppeserver |

### [Moodul 8. Kettad, failisüsteemid ja LVM](../moodul-08-kettad-lvm/index.md)

| Käsk | Tegevus |
|---|---|
| `lsblk -f`, `blkid`, `fdisk -l` | Ketaste, partitsioonide ja failisüsteemide info |
| `fdisk`, `parted` | Partitsioonid |
| `mkfs.ext4`, `mkfs.xfs` | Failisüsteemi loomine |
| `mount`, `umount`, `findmnt` | Haakimine |
| `/etc/fstab`, `findmnt --verify`, `mount -a` | Püsiv haakimine |
| `mkswap`, `swapon`, `free -h` | Saaleala |
| `pvcreate`, `vgcreate`, `lvcreate` | LVM-i loomine |
| `pvs`, `vgs`, `lvs` | LVM-i ülevaade |
| `vgextend`, `lvextend -r` | LVM-i laiendamine |
| `df -h`, `du -sh`, `ncdu` | Kettakasutus |
| `growpart`, `pvresize`, `xfs_growfs`, `resize2fs` | Suurendamine |
| `cryptsetup luksFormat/open/close`, `/etc/crypttab` | Ketta krüpteerimine |
| `dd … oflag=dsync`, `fio`, `iostat -xz` | Jõudluse mõõtmine |
| `smartctl -H`, `smartctl -a`, `smartd` | Ketta tervis |
| `testdisk`, `photorec`, `ddrescue` | Partitsioonide ja failide taastamine |

### [Moodul 9. Varundus ja taastamine](../moodul-09-varundus/index.md)

| Käsk või mõiste | Tegevus |
|---|---|
| 3-2-1, RPO, RTO | Varundusplaani alus |
| `tar --acls --xattrs -czpf`, `tar -xzpf … -C` | Arhiiv koos õigustega, taastamine ajutisse kataloogi |
| `tar --listed-incremental` | Juurdekasvuga tar |
| `rsync -aAX`, `--link-dest` | Koopia teise masinasse, ajalised koopiad |
| `logger -t`, `journalctl -t` | Skripti logi |
| `.timer` + `.service`, `Persistent=`, `OnFailure=` | Ajastamine ja vigadest teatamine |
| `restic init/backup/snapshots/restore/forget/check` | Krüpteeritud deduplitseeriv varundus |
| Taastamistest | Varunduse ainus tõeline kontroll |

### [Moodul 10. Alglaadimine ja süsteemi taastamine](../moodul-10-alglaadimine/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `/etc/default/grub`, `update-grub` | GRUB-i seadistus |
| GRUB-is **e**, `linux` rea lõppu parameeter, **Ctrl+X** | Ühekordne kerneli parameeter |
| `cat /proc/cmdline`, `uname -r` | Kerneli parameetrid ja versioon |
| `update-initramfs -u`, `dracut -f` | initramfs-i uuendamine |
| `systemctl get-default`, `set-default` | Vaike-eesmärk |
| `systemd-analyze blame`, `critical-chain` | Alglaadimise analüüs |
| `journalctl -b`, `dmesg` | Alglaadimise ja kerneli logid |
| `systemd.unit=rescue.target`, `init=/bin/bash`, `rd.break` | Taastamine |
| *Rescue mode*, `mount --rbind`, `chroot`, `grub-install`, `update-grub` | GRUB-i parandamine taastemeedialt |

### [Moodul 11. Kernel ja systemd süvitsi](../moodul-11-kernel-systemd/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `/proc`, `/sys`, `lscpu`, `lspci` | Kerneli ja riistvara info |
| `lsmod`, `modinfo`, `modprobe` | Kerneli moodulid |
| `sysctl`, `/etc/sysctl.d/` | Kerneli parameetrid |
| `grub-set-default`, `grub-reboot`, `grubby --set-default` | Vaikimisi kerneli vahetamine |
| `make olddefconfig`, `make menuconfig`, `make bindeb-pkg` | Kerneli kompileerimine |
| `Wants=`/`Requires=` + `After=`, `list-dependencies` | Teenuste sõltuvused ja järjekord |
| `Type=exec/oneshot/notify`, `EnvironmentFile=` | Teenuse tüüp ja keskkond |
| `teenus@.service`, `.socket`, `.path`, `systemctl --user` | Mallid, pesa- ja teeüksused, kasutajateenused |
| `systemd-analyze security`, `ProtectSystem=`, `DynamicUser=` | Teenuse karastamine |
| `journalctl -xeu`, `systemd-analyze verify`, `reset-failed` | Teenuste tõrkeotsing |

<h2 class="spikker-osa">Süvendusosa</h2>

### [Moodul 12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/index.md)

| Käsk | Tegevus |
|---|---|
| `mdadm --create`, `--detail`, `--fail`, `--add`, `cat /proc/mdstat` | Tarkvaraline RAID |
| `zpool create/status/scrub`, `zfs create/set/snapshot/rollback/send` | ZFS |

### [Moodul 13. Turvalisus](../moodul-13-turvalisus/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `unattended-upgrades`, `dnf-automatic` | Automaatsed turvauuendused |
| `/var/run/reboot-required`, `needrestart`, `dnf needs-restarting -r` | Kas uuendus vajab taaskäivitust |
| `/etc/fail2ban/jail.local`, `fail2ban-client` | Rünnakute blokeerimine |
| `lynis audit system` | Turvaaudit |
| `ss -tulpn`, `nmap` | Ründepind seest ja väljast |
| `find / -xdev -perm -4000` | SUID-failide otsimine |
| `dpkg --verify`, `rpm -Va` | Paigaldatud failide kontroll paketihalduri vastu |
| `aideinit` / `aide --init`, `aide --check` | Süsteemifailide algseis ja võrdlus |
| `sha256sum -c`, `gpg --verify` | Failide terviklus ja allkirjad |
| Avasta → piira → kogu tõendid → taasta → õpi | Turvaintsidendi käsitlemine |

### [Moodul 14. Logid ja tsentraalne logimine](../moodul-14-logid/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `/var/log/`, `last`, `lastb` | Logifailid ja sisselogimised |
| `logger -t silt -p local0.info` | Oma teade logisse |
| `journalctl -o verbose`, `_SYSTEMD_UNIT=`, `-F`, `-g` | journal'i väljad ja filtrid |
| `journald.conf.d/`, `--vacuum-size`, `--list-boots` | journal'i püsivus ja maht |
| `/etc/rsyslog.d/*.conf`, `rsyslogd -N1` | rsyslogi reeglid ja kontroll |
| `/etc/logrotate.d/`, `logrotate -d`, `postrotate` | Logide rotatsioon |
| `imtcp`, `template`, `ruleset`, `dynaFile` | Logiserver |
| `action(type="omfwd" ... queue.type=...)` | Logide saatmine logiserverisse |
| `grep`, `awk`, `sort \| uniq -c`, `lnav` | Logide analüüs |
| `timedatectl`, `chronyc tracking` | Ajasünkroon |

### [Moodul 15. SELinux, AppArmor ja audit](../moodul-15-mac-audit/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `getenforce`, `setenforce`, `sestatus` | SELinuxi režiim |
| `ls -Z`, `restorecon`, `semanage fcontext` | SELinuxi kontekstid |
| `semanage port`, `setsebool -P` | SELinuxi pordid ja tõeväärtused |
| `ausearch -m AVC`, `audit2why` | SELinuxi diagnostika |
| `aa-status`, `aa-complain`, `aa-enforce` | AppArmor |
| `auditctl -w`, `ausearch -k` | Audit |
| `docker compose up -d` (wazuh-docker), `wazuh-agent` | Tsentraalne turvaseire (SIEM) |

### [Moodul 16. Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN](../moodul-16-vorgu-suvendus/index.md)

| Käsk | Tegevus |
|---|---|
| `ip -6 a`, `ip -6 r`, `ip -6 neigh`, `ping -6`, `dig AAAA` | IPv6 |
| `bridge link`, `bridge fdb` | Sild |
| `ip link add … type vlan id 20`, `ip -d link` | VLAN |
| `cat /proc/net/bonding/bond0` | Bond'i olek |
| `sysctl net.ipv4.ip_forward`, `nft … masquerade`, `dnat to` | Ruuter ja NAT |
| `wg genkey`, `wg-quick@wg0`, `wg show` | WireGuard VPN |
| `tcpdump -i liides -n filter` | Pakettide püüdmine |

### [Moodul 17. Konteinerid](../moodul-17-konteinerid/index.md)

| Käsk | Tegevus |
|---|---|
| `podman run -d --name -p -v` | Käivita konteiner |
| `podman ps`, `logs`, `exec`, `stop`, `rm` | Konteinerite haldus |
| `podman build -t`, `Containerfile` | Oma pilt |
| `podman-compose up -d`, `compose.yaml` | Mitu konteinerit |
| `/etc/containers/systemd/*.container` | Konteiner teenusena (Quadlet) |
| `AutoUpdate=registry`, `podman auto-update`, `podman-auto-update.timer` | Automaatsed pildiuuendused |

### [Moodul 18. Veebiserverid](../moodul-18-veebiserverid/index.md)

| Teenus | Paigaldus | Seadistus | Kontroll |
|---|---|---|---|
| nginx | `apt install nginx` | `/etc/nginx/sites-available/` | `nginx -t` |
| TLS (oma CA) | `openssl` | `ssl_certificate`, `ssl_certificate_key` | `openssl s_client`, `curl -v` |
| TLS (avalik) | `certbot --nginx`, ACME | `/etc/letsencrypt/live/<nimi>/fullchain.pem` | `certbot certificates`, `certbot renew --dry-run`, SSL Labs |
| Apache | `apt install apache2` / `dnf install httpd` | `sites-available/`, `a2ensite` / `conf.d/` | `apache2ctl configtest` |
| Caddy | `apt install caddy` | `/etc/caddy/Caddyfile` | `caddy validate` |
| lighttpd | `apt install lighttpd` | `/etc/lighttpd/lighttpd.conf` | `lighttpd -tt -f …` |
| HAProxy | `apt install haproxy` | `/etc/haproxy/haproxy.cfg` | `haproxy -c -f …`, statistikaleht |
| keepalived | `apt install keepalived` | `/etc/keepalived/keepalived.conf` | `ip -br a`, `journalctl -u keepalived` |
| Koormustest | `apt install apache2-utils` | - | `ab -n … -c … URL`, `wrk` |

### [Moodul 19. Andmebaasid](../moodul-19-andmebaasid/index.md)

| Andmebaas | Paigaldus | Klient | Varundus |
|---|---|---|---|
| MariaDB | `apt install mariadb-server` | `sudo mariadb` | `mariadb-dump --single-transaction` |
| PostgreSQL | `apt install postgresql` | `sudo -u postgres psql` | `pg_dump -Fc`, `pg_restore`, `pg_dumpall` |
| SQLite | `apt install sqlite3` | `sqlite3 fail.db` | `.backup`, `.dump` |
| Valkey/Redis | `apt install valkey-server` | `valkey-cli` | RDB/AOF failid |
| PHP | `apt install php-fpm php-mysql` | `fastcgi_pass` | - |

### [Moodul 20. DNS ja nimelahendus](../moodul-20-dns/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `/etc/nsswitch.conf`, `getent hosts` | Lahendamise järjekord, lahenda nagu programmid |
| `resolvectl status/query/flush-caches` | systemd-resolved |
| `dig`, `dig +trace`, `dig -x`, `dig +norecurse` | DNS-päringud ja diagnostika |
| `named.conf.local`, `named.conf.options` | BIND9 tsoonid ja valikud |
| `named-checkconf -z`, `named-checkzone` | Seadistuse ja tsooni kontroll |
| `rndc reload/flush/status` | BIND9 haldus |
| `allow-recursion`, `allow-transfer`, `also-notify` | Ligipääs ja tsooniülekanne |
| `Corefile`, `/etc/dnsmasq.d/` | CoreDNS, dnsmasq |
| `pihole status`, `pihole -q` | Pi-hole |

### [Moodul 21. DHCP](../moodul-21-dhcp/index.md)

| Käsk või fail | Otstarve |
|---|---|
| `/etc/kea/kea-dhcp4.conf` | Kea seadistus: liides, alamvõrk, vahemik, valikud, reserveeringud |
| `kea-dhcp4 -t <fail>` | Seadistuse kontroll enne taaskäivitust |
| `systemctl restart kea-dhcp4-server` | Seadistuse rakendamine (AlmaLinuxis `kea-dhcp4`) |
| `journalctl -u kea-dhcp4-server -f` | DHCP-sõnumite jälgimine logist |
| `/var/lib/kea/kea-leases4.csv` | Antud rendid |
| `networkctl renew`, `nmcli connection up`, `dhclient` | Kliendi rendi uuendamine |
| `tcpdump -ni ens18 port 67 or port 68` | DHCP-liikluse püüdmine |

### [Moodul 22. Faili- ja prindiserverid](../moodul-22-failiserverid/index.md)

| Teenus | Paigaldus | Seadistus | Kontroll |
|---|---|---|---|
| NFS | `apt install nfs-kernel-server` | `/etc/exports` | `exportfs -v`, `showmount -e`, `findmnt` |
| autofs | `apt install autofs` | `/etc/auto.master`, `/etc/auto.*` | `ls` haakepunktis, `findmnt` |
| Samba | `apt install samba` | `/etc/samba/smb.conf`, `smbpasswd -a` | `testparm`, `smbclient`, `smbstatus` |
| NFS ja SMB klient | `nfs-common`, `cifs-utils` | `/etc/fstab` (`nfs`, `cifs` + `credentials=`) | `findmnt`, `nfsstat -m`, `smbclient -L` |
| Prindiserver | `apt install cups` | `lpadmin`, `cupsctl --share-printers`, `https://server:631` | `lpstat -p -o`, `lp`, `/var/log/cups/` |
| Ühiskaust | - | `chmod 2770`, `setfacl -d -m g:grupp:rwx` | `getfacl` |
| S3 (Garage) | konteiner `docker.io/dxflrs/garage` | `garage.toml`, `garage layout/bucket/key`; kliendis `rclone.conf` | `garage status`, `rclone ls`, `restic snapshots` |
| TrueNAS | ISO, eraldi masin/VM | veebiliides: *Storage*, *Datasets*, *Shares*, *Data Protection* | `zpool status`, Windowsi *Previous Versions* |
| Varundus | `apt install restic` | `RESTIC_REPOSITORY`, taimer | `restic snapshots`, taastamistest |

### [Moodul 23. Võrgu infrastruktuur: PXE ja iSCSI](../moodul-23-pxe-iscsi/index.md)

| Teenus | Seadistus | Kontroll |
|---|---|---|
| PXE | Kea `next-server`, `boot-file-name` + TFTP | kliendi võrgualglaadimine |
| TFTP | `tftpd-hpa`, `/srv/tftp` | `tftp <server> -c get <fail>` |
| Automaatne paigaldus | kickstart `inst.ks=`, preseed `url=`, autoinstall | `ksvalidator ks.cfg` |
| iSCSI sihtmärk | `targetcli`, `saveconfig` | `targetcli ls` |
| iSCSI initsiaator | `iscsiadm -m discovery`, `-m node --login` | `iscsiadm -m session`, `lsblk` |

### [Moodul 24. Seire ja jõudlus](../moodul-24-seire/index.md)

| Käsk või tööriist | Kasutus |
|---|---|
| `uptime`, `nproc` | Koormus ja tuumade arv |
| `top`, `htop` | Protsessid, CPU (`wa`, `st`) |
| `free -h` | Mälu (`available`) |
| `vmstat`, `mpstat`, `pidstat`, `iostat -xz` | Jooksev jõudlus |
| `sar` | Jõudluse ajalugu |
| `lsof`, `strace` | Avatud failid, süsteemikutsed |
| node_exporter, Prometheus, PromQL | Mõõdikute kogumine ja päringud |
| Grafana | Armatuurlauad ja häired |
| Uptime Kuma | Kättesaadavus ja sertifikaatide kehtivus |
| Zabbix | Agendiga seire mallidega |
| `tuned-adm list/active/recommend/profile` | Jõudlusprofiilid |
| `/etc/postfix/main.cf`, `/etc/aliases`, `mail`, `mailq` | E-posti teavitused (Postfix relee) |

<h2 class="spikker-osa">Valikmoodulid</h2>

### [Moodul 25. BSD praktikas: OPNsense tulemüür](../moodul-25-opnsense/index.md)

| Teema | Kus / käsk |
|---|---|
| Paigaldus | `installer` / `opnsense`, WAN `vtnet0`, LAN `vtnet1` |
| Konsool | 1 - liidesed, 2 - IP, 8 - kest |
| Veebiliides | `https://<LAN-aadress>`, kasutaja `root` |
| DHCP | *Services* → *Dnsmasq DNS & DHCP* (või Kea) |
| DNS | *Services* → *Unbound DNS* |
| Tulemüür | *Firewall* → *Rules*, esimene sobiv reegel kehtib |
| Aliased | *Firewall* → *Aliases* |
| Pordisuunamine | *Firewall* → *NAT* → *Port Forward* |
| Logid | *Firewall* → *Log Files* → *Live View* |
| Varundus | *System* → *Configuration* → *Backups* |
| FreeBSD | `ifconfig`, `netstat -rn`, `sockstat -4l`, `pfctl -sr` |

### [Moodul 26. Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](../moodul-26-automatiseerimine/index.md)

| Käsk | Tegevus |
|---|---|
| `ansible all -m ping` | Ad-hoc käsk |
| `ansible-playbook -K --check --diff` | Mänguraamat proovirežiimis |
| `ansible-vault create`, `--ask-vault-pass` | Saladused |
| `vagrant up`, `vagrant ssh`, `vagrant destroy` | Labori virtuaalmasinad Vagrantfile'i järgi |
| `ansible-galaxy role init`, `roles:`, `group_vars/` | Rollid ja muutujad |
| `ansible-lint`, `molecule test` | Ansible'i koodi testimine |
| `cloud-init status`, `#cloud-config` | VM-i esmane seadistus |
| `tofu init`, `plan`, `apply`, `destroy` | Virtuaalmasinad koodina (OpenTofu) |

### [Moodul 27. E-posti server](../moodul-27-e-post/index.md)

| Käsk või fail | Tegevus |
|---|---|
| MX, A, PTR, SPF, DKIM, DMARC | E-posti DNS-kirjed |
| `/etc/postfix/main.cf`, `master.cf`, `postconf -n`, `postfix check` | Postfixi seadistus |
| `smtpd_relay_restrictions` | Avatud relee vältimine |
| `mailq`, `postqueue -f`, `/var/log/mail.log` | Järjekord ja logid |
| `/etc/aliases`, `newaliases` | Aliased |
| `/etc/dovecot/conf.d/`, `doveconf -n`, `doveadm` | Dovecot IMAP ja autentimine |
| `opendkim-genkey`, `opendkim-testkey` | DKIM |
| `swaks`, `openssl s_client -starttls smtp`, `curl imaps://` | Testimine |

### [Moodul 28. Kataloogiteenused: OpenLDAP](../moodul-28-openldap/index.md)

| Tegevus | Käsk |
|---|---|
| Paigaldus | `apt install slapd ldap-utils`, `dpkg-reconfigure slapd` |
| Otsing | `ldapsearch -x -H ldap://… -b dc=… "(filter)"` |
| Lisamine | `ldapadd -x -D cn=admin,… -W -f fail.ldif` |
| Muutmine | `ldapmodify … -f fail.ldif` (`changetype: modify`) |
| Parool | `slappasswd`, `ldappasswd … -S <DN>` |
| Kustutamine | `ldapdelete … <DN>` |
| Seadistus | `ldapmodify -Y EXTERNAL -H ldapi:/// -f …` |
| TLS test | `ldapwhoami -x -ZZ …` |
| Klient | `/etc/sssd/sssd.conf`, `getent passwd`, `id` |
| Varundus | `slapcat -n 0`, `slapcat -n 1`, `slapadd` |

### [Moodul 29. Active Directory Linuxis: Samba AD DC](../moodul-29-samba-ad/index.md)

| Tegevus | Käsk |
|---|---|
| DC paketid | `apt install samba-ad-dc krb5-user winbind dnsutils chrony` |
| Domeeni loomine | `samba-tool domain provision --use-rfc2307 --realm=… --domain=… --server-role=dc` |
| Teenus | `systemctl unmask samba-ad-dc`, `systemctl enable --now samba-ad-dc` |
| DNS test | `host -t SRV _ldap._tcp.ad.lab.example` |
| Kerberose test | `kinit administrator`, `klist` |
| Kasutajad | `samba-tool user create/list/setpassword/disable` |
| Grupid | `samba-tool group add`, `group addmembers` |
| DNS-kirjed | `samba-tool dns add dc1 <tsoon> <nimi> A <IP> -U administrator` |
| Linuxi liitmine | `realm discover`, `realm join -U Administrator <domeen>` |
| Ligipääsu piiramine | `realm deny --all`, `realm permit -g <grupp>` |
| Windowsi liitmine | `Add-Computer -DomainName ad.lab.example -Restart` |

### [Moodul 30. Linux töölaual ja WSL](../moodul-30-toolaud-wsl/index.md)

| Teema | Käsk või tööriist |
|---|---|
| Seansi tüüp | `echo $XDG_SESSION_TYPE`, `loginctl` |
| Graafiline režiim | `systemctl get-default`, `systemctl set-default graphical.target` |
| Töölaua lisamine | `apt install ubuntu-desktop-minimal`, `tasksel`, `dnf groupinstall "Server with GUI"` |
| Flatpak | `flatpak remote-add … flathub`, `flatpak install`, `flatpak info --show-permissions` |
| Snap | `snap list`, `snap install` |
| Püsivara | `fwupdmgr get-updates` |
| Printerid | CUPS, `lpstat -p`, `http://localhost:631` |
| Kaugtöölaud | SPICE + `spice-vdagent`, GNOME Remote Desktop (RDP), `xrdp` |
| ID-kaart | id.ee paigaldusjuhend, `pcscd`, `pcsc_scan` |
| WSL | `wsl --install -d`, `wsl -l -v`, `wsl --shutdown`, `/etc/wsl.conf`, `.wslconfig` |

### [Moodul 31. Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](../moodul-31-virtualiseerimine/index.md)

| Tegevus | Käsk või koht |
|---|---|
| Riistvaraline tugi | `grep -cE 'vmx\|svm' /proc/cpuinfo`, `ls /dev/kvm` |
| libvirt | `virsh list --all`, `virt-install`, `virsh console` |
| Proxmoxi versioon ja uuendus | `pveversion -v`, `apt update && apt full-upgrade`, `pve8to9` |
| Proxmoxi VM-id | `qm list/start/shutdown/stop/snapshot/clone/template/destroy`, `qm unlock` |
| Proxmoxi konteinerid | `pveam`, `pct create/start/enter/list` |
| Varundus | `vzdump`, `qmrestore --unique` |
| Proxmox Backup Server | port 8007, `proxmox-backup-manager datastore/user/acl`, *Prune*, *Garbage collection*, *Verify*, *File Restore*, `proxmox-backup-client` |
| Salvestus | `pvesm status` |
| Võrk | `/etc/network/interfaces`, `ifreload -a` |
| Klaster | `pvecm create/add/status/nodes/delnode` |
| XCP-ng | `xsconsole`, `xe vm-list/sr-list/sr-create`, Xen Orchestra |

### [Moodul 32. Kubernetes: k3s](../moodul-32-kubernetes/index.md)

| Tegevus | Käsk või fail |
|---|---|
| Server, agent | `sh k3s-install.sh`, `K3S_URL=… K3S_TOKEN=…`, `/etc/rancher/k3s/config.yaml` |
| Teenused ja logid | `systemctl status k3s` / `k3s-agent`, `journalctl -u k3s` |
| Kubeconfig | `/etc/rancher/k3s/k3s.yaml` → `~/.kube/config` |
| Objektid | `kubectl get`, `describe`, `logs`, `exec`, `apply -f`, `delete -f` |
| Skaleerimine ja uuendus | `kubectl scale`, `set image`, `rollout status/history/undo` |
| Seadistus | ConfigMap, `kubectl create secret generic/tls` |
| Ligipääs väljast | Service, Ingress (Traefik), TLS Secret |
| Püsiandmed | PVC, StorageClass `local-path` |
| Pakid | `helm repo add`, `install`, `upgrade`, `rollback` |
| Hooldus | `kubectl cordon/drain/uncordon`, `k3s etcd-snapshot save`, `kubectl top` |
| Eemaldus | `k3s-uninstall.sh`, `k3s-agent-uninstall.sh` |

### [Moodul 33. FreeBSD server](../moodul-33-freebsd/index.md)

| Tegevus | Käsk või fail |
|---|---|
| Versioon ja riistvara | `freebsd-version -kru`, `sysctl hw.model hw.physmem`, `geom disk list` |
| Paketid | `pkg install/search/info/upgrade/autoremove`, `pkg audit -F` |
| Baassüsteemi uuendus | `freebsd-update fetch install`, `freebsd-update upgrade -r X` |
| Teenused | `sysrc x_enable=YES`, `service x start/status`, `service -e` |
| Kasutajad | `adduser`, `pw useradd/usermod/groupmod`, `vipw`, grupp `wheel`, `doas` |
| Võrk | `ifconfig`, `netstat -rn`, `sockstat -4l`, `rc.conf` (`ifconfig_vtnet0`, `defaultrouter`) |
| ZFS | `zfs list`, `zfs snapshot`, `bectl list/create/activate` |
| Tulemüür | `/etc/pf.conf`, `pfctl -nf/-f/-sr/-si`, tabelid |
| Jailid | `/etc/jail.conf`, `service jail start`, `jls`, `jexec`, `pkg -j`, `service -j` |
| Logid | `/var/log/messages`, `/var/log/auth.log`, `/var/mail/root` (periodic) |

### [Moodul 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](../moodul-34-sertifikaadikeskus/index.md)

| Käsk või fail | Tegevus |
|---|---|
| `step ca init --acme` | loob juur- ja vahe-CA ning ACME väljastaja |
| `/etc/step-ca/config/ca.json` | CA seadistus, väljastajad, kehtivusajad |
| `step certificate fingerprint root_ca.crt` | juur-CA sõrmejälg |
| `step ca bootstrap --ca-url … --fingerprint … --install` | kliendi sidumine CA-ga ja CA usaldamine |
| `step ca certificate nimi a.crt a.key` | sertifikaadi taotlemine |
| `step certificate inspect a.crt --short` | sertifikaadi uurimine |
| `step ca renew`, `cert-renewer@nimi.timer` | uuendamine käsitsi ja automaatselt |
| `step ca revoke` | tühistamine |
| `certbot --server https://ca…/acme/acme/directory` | ACME oma CA-st |
| `update-ca-certificates`, `update-ca-trust` | CA usaldamine Linuxis |
| `Import-Certificate … Cert:\LocalMachine\Root`, `certutil -addstore Root` | CA usaldamine Windowsis |
| GPO → *Public Key Policies* → *Trusted Root Certification Authorities* | CA usaldamine kõigis domeeni arvutites |

</div>

<!-- navigatsioon -->
---

[← Käskude loend](kasud.md) · [Sisukord](../../README.md#sisukord) · [Harjutusfailid →](harjutusfailid.md)
<!-- /navigatsioon -->
