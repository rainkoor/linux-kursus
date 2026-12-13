# Laboritöö 7. Võrk, SSH ja tulemüür (Ubuntu)
# Käivita Ubuntu masinas pärast 10. osa (enne koristamist).

pealkiri "4. Püsiv võrguseadistus"
kontroll "/etc/netplan/60-lisa-aadress.yaml on olemas, õigused 600" oigused_on /etc/netplan/60-lisa-aadress.yaml 600
kontroll "Netplani fail sisaldab aadressi" grep -Eq '^[[:space:]]+- *[0-9.]+/[0-9]+' /etc/netplan/60-lisa-aadress.yaml
kontroll "Netplani seadistus on loetav (netplan get)" netplan get
kontroll "Lisa-aadress on liidesel olemas" \
    bash -c 'a=$(grep -Eo "[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/[0-9]+" /etc/netplan/60-lisa-aadress.yaml | head -1); ip -o -4 addr show | grep -q " ${a%/*}/"'

pealkiri "3. Teenused"
kontroll "nginx on paigaldatud ja töötab" lubatud_ja_aktiivne nginx

pealkiri "5. SSH-võtmed"
kontroll "Kasutajal $KASUTAJA on fail ~/.ssh/authorized_keys võtmega" \
    bash -c "grep -Eq '^(ssh-ed25519|ssh-rsa|ecdsa-)' '$KODU/.ssh/authorized_keys'"
kontroll "~/.ssh õigused 700 ja authorized_keys 600" \
    bash -c "[[ \$(stat -c %a '$KODU/.ssh') == 700 && \$(stat -c %a '$KODU/.ssh/authorized_keys') == 600 ]]"

pealkiri "7. SSH-serveri karastamine"
kontroll "/etc/ssh/sshd_config.d/10-karastamine.conf on olemas" test -f /etc/ssh/sshd_config.d/10-karastamine.conf
kontroll "sshd seadistus on süntaksilt korras" sshd -t
kontroll "PermitRootLogin no" sshd_seade "permitrootlogin no"
kontroll "PasswordAuthentication no" sshd_seade "passwordauthentication no"
kontroll "KbdInteractiveAuthentication no" sshd_seade "kbdinteractiveauthentication no"
kontroll "MaxAuthTries 3" sshd_seade "maxauthtries 3"

pealkiri "8. Tulemüür"
kontroll "ufw on sees" bash -c 'ufw status | grep -q "^Status: active"'
kontroll "Vaikimisi keelatakse sissetulev liiklus" bash -c 'ufw status verbose | grep -q "deny (incoming)"'
kontroll "SSH (OpenSSH) on lubatud" bash -c 'ufw status | grep -Eq "^OpenSSH +ALLOW"'
kontroll "Veebiserver on lubatud profiiliga Nginx HTTP (8.5)" bash -c 'ufw status | grep -Eq "^Nginx HTTP +ALLOW"'
kontroll "Eraldi port 80 reegel Debiani aadressile on eemaldatud (8.5)" bash -c 'ufw status | grep -q "^Status: active" && ! ufw status | grep -Eq "^80/tcp +ALLOW +[0-9]"'

pealkiri "10. Kellaaeg"
kontroll "Kell on NTP-ga sünkroonis" bash -c '[[ "$(timedatectl show -p NTPSynchronized --value)" == yes ]]'
