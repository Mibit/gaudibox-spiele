# Gaudibox-Spiele

Bewegungsspiele für die [Gaudibox](https://github.com/Mibit/gaudibox), eine selbstgebaute Spielkonsole für Kleinkinder
(2–5 Jahre), die mit dem ganzen Körper gesteuert wird.

## Aufbau

```
spiele/<id>/
  spiel.json   Name, Version, Alter, Icon, Beschreibung
  index.html   das Spiel (läuft im Browser der Gaudibox, Vollbild)
  ...          weitere Dateien (Bilder, Töne)
```

Ein Spiel bindet `/gaudibox.js` ein. Darüber meldet es, wie viele Kinder es sieht
(`Gaudibox.melden({players: 2})`), und bekommt Ereignisse wie `sperre`, `freigabe`, `warnung`,
`ansage` und `button`. Ohne Gaudibox, zum Beispiel am Laptop, läuft das Spiel trotzdem.

## Neues Spiel veröffentlichen

1. Ordner `spiele/<id>/` mit `spiel.json` und `index.html` anlegen.
2. Bei Änderungen an einem Spiel die `version` in seiner `spiel.json` erhöhen.
3. Einen Tag setzen und pushen, zum Beispiel `git tag v1.1.0 && git push --tags`.

GitHub Actions packt dann jedes Spiel als ZIP, erzeugt `katalog.json` und hängt beides an das
Release. Die Gaudibox und Home Assistant sehen das neue Release automatisch.

## Regeln für Spiele

- Man kann nicht verlieren. Kein Zeitdruck, keine Texte, die man lesen muss.
- Große Ziele, langsame Bewegungen, viel Lob (Ton, Sterne).
- Keine Werbung, keine externen Links, keine Daten nach außen. Das Kamerabild bleibt im Browser.
