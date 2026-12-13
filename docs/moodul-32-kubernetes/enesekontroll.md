<!-- navigatsioon -->
[← Moodul 32. Kubernetes: k3s](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 32. k3s klaster →](labor.md)
<!-- /navigatsioon -->

# Moodul 32. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Kubernetes on mõeldud mitme serveri jaoks." markdown>

**1.** Millal piisab Kubernetese asemel Compose'ist või Quadletist?

- Kui teenuseid on vähe ja need töötavad ühes serveris
- Mitte kunagi
- Kui rakendus vajab mitut serverit ja automaatset taastumist
- Kui on vaja Ingressi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kaitse tuleb õigustest ja andmebaasi krüpteerimisest." markdown>

**2.** Kas Kubernetese Secret on vaikimisi krüpteeritud?

- Jah, alati
- Ei - see on ainult base64-kodeeritud
- Ainult k3s-is
- Ainult Helmi korral

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Podide arvu muudab `kubectl scale`, sõlme tühjendab `kubectl drain`." markdown>

**3.** Mida teeb `kubectl rollout undo`?

- Kustutab Deploymenti
- Võtab viimase uuenduse tagasi
- Suurendab podide arvu
- Tühjendab sõlme

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Pode hallatakse tavaliselt Deploymenti kaudu." markdown>

**4.** Mis on Kubernetes'es **pod**?

- Klastri sõlm
- Väikseim käivitatav üksus: üks või mitu konteinerit ühise võrgu ja köidetega
- Pildiregister
- Teenuse tüüp

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt „3 koopiat“ - kui üks pod kaob, luuakse uus." markdown>

**5.** Mida tähendab **deklaratiivne** haldus?

- Iga sammu käsitsi tegemine
- Kirjeldad soovitud oleku; kontrollerid hoiavad tegeliku oleku sellega kooskõlas
- Käsud skriptis
- Ainult veebiliides

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Tüübid: ClusterIP, NodePort, LoadBalancer." markdown>

**6.** Kuidas teab **Service**, millistele podidele liiklust saata?

- IP-aadresside järgi
- Siltide (*labels*) ja valija (*selector*) järgi
- Podi nime järgi
- Sõlme järgi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Valmimata pod ei saa päringuid, kuid seda ei taaskäivitata." markdown>

**7.** Mis vahe on `readinessProbe`-il ja `livenessProbe`-il?

- Vahet ei ole
- Readiness otsustab, kas pod saab liiklust; liveness, kas konteiner tuleb taaskäivitada
- Liveness on ainult andmebaaside jaoks
- Readiness taaskäivitab

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`requests` on ajastamiseks broneeritud hulk, `limits` ülempiir." markdown>

**8.** Mis juhtub, kui konteiner ületab mälu `limits` väärtuse?

- Midagi
- Kernel lõpetab konteineri (OOMKilled)
- Pod liigub teise sõlme kohe
- Limiti suurendatakse

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="k3s-is on vaikimisi kontroller Traefik." markdown>

**9.** Mis on **Ingress**?

- Võrgukaart
- Reeglid, mis suunavad välise HTTP(S) liikluse nime ja tee järgi teenustele
- Podide register
- Tulemüür

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`local-path` salvestus seob andmed ühe sõlmega." markdown>

**10.** Mis on **PVC**?

- Podi konfiguratsioon
- Püsiva salvestuse taotlus, mille StorageClass rahuldab
- Võrgureegel
- Pildi versioon

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Milliseid probleeme lahendab konteinerite orkestreerimine võrreldes Quadleti või Compose'iga ühes masinas? Millal Kubernetest ei tasu kasutada?

<details>
<summary>Vastus</summary>

Mitme masina vahel ajastamine, konteinerite taaskäivitamine **teises masinas** sõlme rikke korral, skaleerimine, katkestuseta uuendused ja tagasivõtt, teenuste leidmine nime järgi, ühtne seadistuse ja saladuste haldus. Ei tasu, kui teenuseid ja servereid on vähe - Compose/Quadlet on lihtsam ja töökindlam ning Kubernetese hooldus nõuab aega ja oskusi.

</details>

**2.** Nimeta Kubernetese juhtkihi komponendid ja sõlme komponendid ning nende ülesanded.

<details>
<summary>Vastus</summary>

Juhtkiht: kube-apiserver (ainus sissepääs, API), etcd (klastri olek), kube-scheduler (valib podile sõlme), kube-controller-manager (hoiab soovitud olekut). Sõlm: kubelet (käivitab konteinerid ja annab olekust teada), konteinerikäitur (containerd), kube-proxy (teenuste liikluse suunamine), CNI (podivõrk).

</details>

**3.** Mida tähendab deklaratiivne haldus ja „soovitud olek“? Too näide.

<details>
<summary>Vastus</summary>

Kirjeldatakse lõpptulemust, mitte samme; kontrollerid võrdlevad pidevalt tegelikku olekut soovituga ja parandavad erinevused. Näide: Deployment `replicas: 3` - kui üks pod kustub, luuakse automaatselt uus.

</details>

**4.** Mis on pod ja miks ei käivitata rakendust tavaliselt otse podina, vaid Deploymentiga?

<details>
<summary>Vastus</summary>

Pod on üks või mitu ühise võrgu ja kettaga konteinerit - väikseim käivitatav üksus. Pod on ajutine: kui see kustub või sõlm rikneb, ei looda seda ise uuesti. Deployment hoiab soovitud arvu koopiaid, loob kadunud podid uuesti ja haldab uuendusi.

</details>

**5.** Mis on Service ja kuidas see teab, millistele podidele liiklust saata? Nimeta kolm teenuse tüüpi.

<details>
<summary>Vastus</summary>

Püsiv nimi ja IP-aadress podide hulgale; liiklus saadetakse kõigile valmis podidele, mille sildid vastavad teenuse `selector`-ile. Tüübid: ClusterIP (klastri sees), NodePort (iga sõlme pordil 30000–32767), LoadBalancer (väline aadress; k3s-is ServiceLB).

</details>

**6.** Mis vahe on `readinessProbe`-il ja `livenessProbe`-il?

<details>
<summary>Vastus</summary>

`readinessProbe` otsustab, kas pod saab liiklust (mittevalmis pod eemaldatakse teenusest); `livenessProbe` otsustab, kas konteiner on elus (ebaõnnestumisel taaskäivitatakse).

</details>

**7.** Mis vahe on ressursside `requests` ja `limits` väärtustel? Mis juhtub, kui konteiner ületab mälupiirangu?

<details>
<summary>Vastus</summary>

`requests` - garanteeritud osa, mille järgi ajastaja valib sõlme; `limits` - ülempiir (cgroup). Mälupiirangu ületamisel tapab kernel konteineri (`OOMKilled`) ja kubelet taaskäivitab selle.

</details>

**8.** Kuidas toimub järkjärguline uuendus ja kuidas vigane uuendus tagasi võtta?

<details>
<summary>Vastus</summary>

Uued podid luuakse ükshaaval ja vanad eemaldatakse alles siis, kui uued on valmis, nii et teenus jätkub. Tagasi: `kubectl rollout undo deployment/<nimi>` (või eelmine manifest Gitist + `kubectl apply`).

</details>

**9.** Mis vahe on ConfigMap'il ja Secret'il? Kas Secret on krüpteeritud?

<details>
<summary>Vastus</summary>

ConfigMap - tavaline seadistus; Secret - saladused (paroolid, võtmed, sertifikaadid), mida saab eraldi õigustega kaitsta. Secret on vaikimisi ainult base64-kodeeritud, mitte krüpteeritud; krüpteerimine andmebaasis tuleb eraldi sisse lülitada ja Gitis kasutatakse Sealed Secrets'i, SOPS-i vms.

</details>

**10.** Mis on Ingress ja Ingressi kontroller? Milline kontroller on k3s-is vaikimisi?

<details>
<summary>Vastus</summary>

Ingress on reegel, mis suunab HTTP(S) päringu nime ja tee järgi teenusele; kontroller on pöördpuhver, mis reegleid täidab. k3s-is Traefik.

</details>

**11.** Mis on PVC ja StorageClass? Mis on `local-path` salvestuse puudus mitmesõlmelises klastris?

<details>
<summary>Vastus</summary>

PVC on podi taotlus püsiketta järele (suurus, ligipääsuviis); StorageClass määrab, kuidas ja kust ketas luuakse. `local-path` hoiab andmeid ühe sõlme kohalikul kettal - pod on selle sõlmega seotud ja sõlme rikke korral pole andmed teistele kättesaadavad.

</details>

**12.** Kuidas viid sõlme hoolduseks klastrist välja ja tagasi? Mis juhtub podidega ootamatu sõlme rikke korral?

<details>
<summary>Vastus</summary>

`kubectl cordon <sõlm>`, `kubectl drain <sõlm> --ignore-daemonsets --delete-emptydir-data`, hooldus, `kubectl uncordon <sõlm>`. Ootamatul rikkel muutub sõlm `NotReady`-ks ja vaikimisi ~5 minuti pärast käivitatakse selle podid teistes sõlmedes (v.a podid, mis on seotud kohaliku kettaga).

</details>

## Praktilised miniülesanded

**1.** Kirjuta käsud, mis näitavad kõigi nimeruumide podid koos sõlmedega ja viimased sündmused nimeruumis `kool`.

<details>
<summary>Lahendus</summary>

```bash
kubectl get pods -A -o wide
kubectl get events -n kool --sort-by=.lastTimestamp
```

</details>

**2.** Kirjuta Deploymenti manifest `whoami` (pilt `docker.io/traefik/whoami`, 2 koopiat, port 80) ja sellele Service.

<details>
<summary>Lahendus</summary>

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: whoami
spec:
  replicas: 2
  selector:
    matchLabels:
      app: whoami
  template:
    metadata:
      labels:
        app: whoami
    spec:
      containers:
        - name: whoami
          image: docker.io/traefik/whoami
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: whoami
spec:
  selector:
    app: whoami
  ports:
    - port: 80
      targetPort: 80
```

</details>

**3.** Deploymenti `kool` uus versioon ei käivitu. Kirjuta käsud, millega leiad põhjuse ja võtad uuenduse tagasi.

<details>
<summary>Lahendus</summary>

```bash
kubectl rollout status deployment/kool -n kool
kubectl get pods -n kool
kubectl describe pod -n kool <uue-podi-nimi>      # sündmused: ImagePullBackOff, CrashLoopBackOff, OOMKilled…
kubectl logs -n kool <uue-podi-nimi> --previous   # kui konteiner käivitus ja kukkus
kubectl rollout undo deployment/kool -n kool
```

</details>

**4.** Kirjuta käsud, mis tühjendavad sõlme `k3s3` hoolduseks ja toovad selle pärast tagasi.

<details>
<summary>Lahendus</summary>

```bash
kubectl cordon k3s3
kubectl drain k3s3 --ignore-daemonsets --delete-emptydir-data
# … hooldus …
kubectl uncordon k3s3
```

</details>

**5.** Suurenda Deploymenti `kool` koopiate arvu kolmeni ja kontrolli, millistel sõlmedel podid töötavad.

<details>
<summary>Lahendus</summary>

```bash
kubectl scale deployment kool --replicas=3
kubectl get pods -l app=kool -o wide
```

</details>

<!-- navigatsioon -->
---

[← Moodul 32. Kubernetes: k3s](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 32. k3s klaster →](labor.md)
<!-- /navigatsioon -->
