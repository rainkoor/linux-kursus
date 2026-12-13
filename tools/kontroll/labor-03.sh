# Laboritöö 3. Kasutajad, grupid ja jagatud kataloogid (Ubuntu)
# Käivita pärast 7. osa punkti 7.1 (enne koristamist).

pealkiri "2. Grupid ja kasutajad"
kontroll "Grupp tarkvara on olemas" getent group tarkvara
kontroll "Grupp turundus on olemas" getent group turundus
for k in mari jaan kati toomas; do
    kontroll "Kasutaja $k on olemas, kest /bin/bash ja kodukataloog olemas" \
        bash -c "[[ \"\$(getent passwd $k | cut -d: -f7)\" == /bin/bash && -d /home/$k ]]"
done
kontroll "Kasutaja mari kirjeldus on „Mari Maasikas“" bash -c '[[ "$(getent passwd mari | cut -d: -f5)" == "Mari Maasikas"* ]]'
kontroll "mari on grupis tarkvara" on_grupis mari tarkvara
kontroll "kati on grupis turundus" on_grupis kati turundus
kontroll "jaan on grupis turundus (7.1)" on_grupis jaan turundus
kontroll "jaan ei ole enam grupis tarkvara (7.1)" bash -c 'id jaan && ! id -nG jaan | tr " " "\n" | grep -qx tarkvara'
kontroll "mari, jaan ja kati peavad esimesel sisselogimisel parooli vahetama (chage -d 0)" \
    bash -c 'for k in mari jaan kati; do [[ "$(getent shadow $k | cut -d: -f3)" == 0 ]] || exit 1; done'

pealkiri "3. Õigused kodukataloogis"
kontroll "/home/mari/plaan.txt on olemas ja õigustega 600" oigused_on /home/mari/plaan.txt 600

pealkiri "4. Osakondade kataloogid"
kontroll "/srv/firma/tarkvara: root:tarkvara, 2770" bash -c '[[ "$(stat -c %U:%G:%a /srv/firma/tarkvara)" == root:tarkvara:2770 ]]'
kontroll "/srv/firma/turundus: root:turundus, 2770" bash -c '[[ "$(stat -c %U:%G:%a /srv/firma/turundus)" == root:turundus:2770 ]]'
kontroll "/srv/firma/ühine: kõik saavad kirjutada, sticky bit on sees" \
    bash -c 'm=$(stat -c %a /srv/firma/ühine); [[ ${#m} == 4 && ${m:0:1} =~ [1357] && ${m:3:1} =~ [2367] ]]'
kontroll "/srv/firma/teated: omanik toomas, teised saavad lugeda, aga mitte kirjutada" \
    bash -c 'm=$(stat -c %a /srv/firma/teated); [[ "$(stat -c %U /srv/firma/teated)" == toomas && ${m: -1} =~ [57] && ! ${m: -2:1} =~ [2367] ]]'

pealkiri "5. Õiguste testimine"
kontroll "/srv/firma/tarkvara/kood.py kuulub grupile tarkvara (SGID töötab)" \
    bash -c '[[ "$(stat -c %G /srv/firma/tarkvara/kood.py)" == tarkvara ]]'
kontroll "Teade /srv/firma/teated/info.txt on olemas" test -s /srv/firma/teated/info.txt

pealkiri "6. Piiratud sudo õigus"
kontroll "/etc/sudoers.d/toomas on olemas ja süntaks korras" visudo -cf /etc/sudoers.d/toomas
kontroll "toomas tohib käivitada apt update ja apt upgrade" \
    bash -c 'l=$(sudo -l -U toomas); grep -q "/usr/bin/apt update" <<<"$l" && grep -q "/usr/bin/apt upgrade" <<<"$l"'
kontroll "toomas ei tohi käivitada kõike (ALL)" bash -c 'id toomas && ! sudo -l -U toomas | grep -Eq "\) (NOPASSWD: )?ALL$"'
kontroll "toomas ei ole grupis sudo" bash -c 'id toomas && ! id -nG toomas | tr " " "\n" | grep -qx sudo'
