# Laboritöö 32. k3s klaster - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 1.2)

*Milline Kubernetese versioon paigaldati? Milliseid pode on nimeruumis `kube-system` ja mis on igaühe ülesanne (teooria punkt 32.4)? Milline protsess kuulab pordil 6443?*

**Vastus:**


## K2 (punkt 2.3)

*Milline on iga sõlme roll (`ROLES`), sisemine IP ja konteinerikäitur (`CONTAINER-RUNTIME`)? Kui palju mälu ja protsessorit on sõlmel `k3s2` podide jaoks saadaval (`Allocatable`)? Miks on agendi liitumisluba saladus?*

**Vastus:**


## K3 (punkt 3.1)

*Millistes sõlmedes podid töötavad? Milline IP-aadress on igal podil ja milline teenusel `kool`? Millisest võrgust need aadressid on (teooria punkt 32.4)?*

**Vastus:**


## K4 (punkt 3.3)

*Mis juhtus pärast podi kustutamist ja kui kiiresti? Milline Kubernetese komponent selle tegi ja miks (soovitud ja tegelik olek)?*

**Vastus:**


## K5 (punkt 4.2)

*Mitu podi töötas vigase uuenduse ajal ja milline oli uue podi olek (`STATUS`) ning sündmus `describe` väljundis? Kas teenus katkes? Miks?*

**Vastus:**


## K6 (punkt 4.3)

*Miks tuleb muudatus lõpuks teha manifesti, kui sama tulemuse saab ka käsuga `kubectl scale` või `set image`?*

**Vastus:**


## K7 (punkt 5.3)

*Kas lehe muudatus jõudis podidesse ilma taaskäivituseta (vihje: kulub kuni minut)? Milleks on `rollout restart`? Mida näitas Secret'i YAML ja miks ei tohi Secret'i manifesti Giti panna?*

**Vastus:**


## K8 (punkt 6.3)

*Kas HTTPS töötas ilma hoiatuseta? Viimane käsk saatis päringu sõlmele `k3s3` - kas vastus tuli, isegi kui sellel sõlmel ei pruugi `kool` podi olla? Miks? Milline komponent päringu vastu võttis?*

**Vastus:**


## K9 (punkt 6.4)

*Kui kiiresti muutus `k3s3` olekuks `NotReady`? Millal käivitati selle podid teistes sõlmedes ja miks just siis? Kas veebileht vastas kogu aja jooksul aadressil `kool.k8s.lab.example` (kliendi `hosts` failis on `k3s1`)? Mis oleks juhtunud, kui välja oleks lülitatud `k3s1`?*

**Vastus:**


## K10 (punkt 7.2)

*Mis olekus oli PVC enne Deploymenti loomist ja pärast (vihje: `WaitForFirstConsumer`)? Kas andmed säilisid podi kustutamisel? Millises sõlmes ja kataloogis andmed asuvad ning mis juhtub selle sõlme rikke korral?*

**Vastus:**


## K11 (punkt 8.2)

*Mitu Kubernetese objekti lõi üks `helm install` (`kubectl get all -n demo`)? Mis muutus pärast `upgrade` ja `rollback` käske? Kuidas hoiaksid Helmi paigalduse seadeid korratavana?*

**Vastus:**


## K12 (punkt 9.3)

*Millised podid jäid `k3s2`-sse pärast `drain`-i ja miks (vihje: DaemonSet)? Kas veebileht vastas `k3s1` teenuse peatamise ajal? Mis on sinu varukoopias ja mida see **ei** sisalda?*

**Vastus:**


## K13 (10. osa)

*Võrdle laboritöö 17 (Podman, Compose, Quadlet) ja selle laboritöö lahendust: mida Kubernetes juurde andis ja mis läks keerulisemaks? Millises olukorras soovitaksid kooli serverile Quadletti ja millises Kubernetest?*

**Vastus:**


## K14 (10. osa)

*Joonista (ASCII või Mermaid) oma klastri skeem: sõlmed ja IP-d, Traefik, teenus `kool`, podid, PVC ja klient. Märgi joonisele kõik üksikud rikkepunktid ja kirjuta iga juurde, kuidas selle kõrvaldaksid.*

**Vastus:**
