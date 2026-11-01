# Korrektur der Icon-Größe – Version 144

Die Rückmeldung zum zu kleinen Installations-/Launcher-Icon wurde umgesetzt.
Ursache: schwarzer Originalrand plus zusätzliche Verkleinerung auf 46/108
bei adaptiven und 66 % bei runden/maskierbaren Icons.

- Originaldatei unverändert erhalten. Export schneidet ausschließlich 100 Pixel
  äußeren schwarzen Leerraum je Seite ab (1536 → 1336 Pixel).
- Alle bisherigen Pixelabmessungen/Dichten bleiben erhalten.
- Adaptiver Vordergrund: Motiv 72/108 statt 46/108; runde und maskierbare Icons
  100 % statt 66 %. Damit füllt das Logo den Launcher-Ausschnitt wieder aus.
- Export auch für Legacy-, Web-, Apple-Icons und LGI-Karten erneut ausgeführt.
- Runde Vorschau geprüft: Barcode und Buchstaben bleiben vollständig sichtbar;
  die Systemmaske beschneidet lediglich die dekorativen äußeren Ecken.
- Version 144 in Android und Web-App, neue Cache-Kennungen. Die Erhöhung ist
  durch den ausdrücklich gewünschten Abruf über die Update-Funktion autorisiert.
- APK und HTML unter `Privat/BarcodeAudiScanner_ver144.apk` beziehungsweise
  `Privat/BarcodeAudiScanner_ver144.html`; ältere Archive bleiben erhalten.
- Build und Signaturprüfung siehe Prüfergebnis am Ende. Die vorhandenen
  Teilen-/Easy-Launcher-Tests bestehen. Kein Gerät angeschlossen: reale
  Installations-/Launcher-Prüfung bitte nach Update durchführen.
- Weiterhin keine funktionalen Änderungen, kein neuer Schlüssel, keine Build-Pipeline.

Die folgenden Angaben dokumentieren den vorherigen Austausch in Version 143;
für die jetzigen Größen sind die oben beschriebenen Werte maßgeblich.

## Vorheriger Austausch – Version 143

## Änderungen

Verbindliche Quelle: `Privat/IconDesign/lgi-original.png`, unverändert aus dem
Nutzer-Upload `LGI_Logo_Original_Codex.zip`, 1536 × 1536 Pixel. SHA-256:
`aeef359deec37f783c51138cc77b45d545d0c95ea4733ed6fad54a0ea9587c9c`.
Keine generative Bearbeitung. Schwarzer Hintergrund, silberne LGI-Buchstaben,
flacher Barcode und rote Scanlinie bleiben erhalten.

- Launcher und runde Icons in mdpi bis xxxhdpi ersetzt (48–192 px).
- Adaptive Vordergründe in allen fünf Dichten (108–432 px), schwarzer Hintergrund.
  46-dp-Quadrat innerhalb des sicheren 66-dp-Kreises; keine abgeschnittenen Buchstaben.
- Web-/Apple-/PWA-Icons, maskierbare Icons, LGI-Logo und sämtliche LGI-Freigabekarten
  ersetzt. Kartentexte und Rahmen erhalten; alte Logo-Fläche vollständig abgedeckt.
- Alte Export-Masterdatei durch identische Kopie des Originals ersetzt;
  Python-Export sowie Windows-/Linux-Starter und Maskenvorschau aktualisiert.
- Asset-Referenzen erhalten; PWA-Icon-Abfragekennung und Shell-/Runtime-Cache
  auf neuen Logo-Stand gesetzt. Keine Änderung der App-Version.
- `docs/` ausschließlich durch Gradle aus den Assets synchronisiert.
- Manifest verwendet weiter dieselben Launcher-Ressourcennamen. Kein separates
  Splash-Logo vorhanden; Android-Systemstart verwendet das erneuerte Launcher-Icon.
- Web-Oberfläche und native Dialoge auf Bildreferenzen durchsucht. Die drei
  eingebetteten Entwicklerprojekt-Bilder sowie Easy-Launcher-Grafiken gehören
  zu anderen Apps und bleiben erhalten. Kein weiteres eingebettetes LGI-Logo gefunden.
- Historische HTML-/APK-Archive bleiben historische Sicherungen. Neue APK:
  `Privat/BarcodeAudiScanner_ver143_LGI.apk`, HTML: `Privat/BarcodeAudiScanner_ver143_LGI.html`.

Git-Sicherung des Ausgangsstands: Branch `backup/lgi-logo-before-2026-11-01`,
Commit `6dcd7ed`. Vorherige Ressourcen bleiben in Git nachvollziehbar.
Paketname, Versionsnummer 143, App-Funktionen und Signaturkonfiguration unverändert.
Keine GitHub Actions oder Cloud-Build-Pipeline angelegt.

## Prüfungen

- Original und Exportvorschau visuell geprüft, einschließlich runder Maske und Karte.
- XML-Dateien geparst; alle Asset-Bilder dekodierbar; adaptive Dichteabmessungen geprüft.
- `node scripts/test-share-link.cjs`: bestanden (10 Fälle).
- `node scripts/test-easy-launcher-link.cjs`: bestanden.
- `bash scripts/build-apk.sh --offline`: erfolgreich (finaler Build, 24 s).
- `lintDebug` mit Netzwerk ausgeführt: scheitert am bestehenden `NewApi`-Fehler
  in `app/src/main/res/values/themes.xml:6` (`windowLayoutInDisplayCutoutMode`,
  minSdk 24). Die Datei ist gegenüber dem Sicherungscommit unverändert.
  Weitere Bestandswarnungen stehen im lokalen Bericht
  `app/build/intermediates/lint_intermediate_text_report/debug/lintReportDebug/lint-results-debug.txt`.
  Keine Unterdrückung und keine funktionale Theme-Änderung vorgenommen.
- `apksigner verify`: bestanden; vorgeschriebener SHA-256-Fingerprint bestätigt.
- `aapt dump badging`: Paket und Version 143 sowie minSdk 24 / targetSdk 35 bestätigt.
- Alle eingebetteten APK-Assets byteweise mit aktuellen Quellen verglichen;
  erzeugte `docs/`-Dateien byteweise mit Assets verglichen: identisch.
- `git diff --check`: bestanden. Kein Android-Gerät über ADB angeschlossen.
- Geräte-/Emulatortest von Launcher, Android-12+-Splash und installierter PWA
  hier nicht durchgeführt. Nach Installation auf einem Android-Gerät nachholen.
- Externe Social-Media-Vorschaubilder können trotz aktualisierter Dateien beim
  jeweiligen Anbieter zwischengespeichert bleiben.
- Androids Updateprüfung erkennt bei unveränderter Version 143 keine höhere
  Versionsnummer; die neue APK direkt installieren. Signaturkompatibilität prüfen.

## Lokal in Visual Studio Code bauen

1. JDK 17, Android SDK Platform 35 und Build Tools 35 installieren.
   `local.properties` lokal auf den SDK-Pfad setzen.
2. Nur bei erneutem Bildexport: `py -3 -m pip install Pillow`, dann
   `py -3 Privat/IconDesign/export-icons.py` (Linux: `python3`).
3. Windows: `.\gradlew.bat --no-daemon assembleDebug lintDebug` oder VS-Code-Aufgabe
   **Build APK**. Linux hier: `bash scripts/build-apk.sh lintDebug`.
   Keine Aufgabe für Versionserhöhung oder Veröffentlichung erforderlich.
4. APK: `app/build/outputs/apk/debug/BarcodeAudiScanner_ver143.apk`.
5. Mit SDK-Werkzeugen prüfen:
   `apksigner verify --verbose --print-certs <APK>` und `aapt dump badging <APK>`.
   Erwartetes Paket: `de.parip69.barcodeaudiscanner`, Version 143,
   Zertifikat SHA-256:
   `b46b439e36ed2de248b9085cb4b457b74ba70b5beb823962e9c931ce79104d28`.
   Den vorhandenen Entwicklungs-Keystore niemals ersetzen.
6. APK auf Gerät installieren und Launcher, Splash, Teilen, Einstellungen und
   Dialoge kontrollieren. Alte lokale Archive nicht überschreiben.

## Prüfergebnis Version 144

- Lokaler Gradle-APK-Build erfolgreich (20 s).
- `apksigner verify` erfolgreich; derselbe vorgeschriebene SHA-256-Fingerprint.
- `aapt dump badging`: Paket unverändert, versionCode/versionName 144.
- Alle PNG-Icons und Web-Assets in der APK byteweise gegen Quellen geprüft.
- Alle fünf adaptiven Dichteabmessungen und lokale HTML-Dateiverweise geprüft.
- Beide vorhandenen Node-Tests und `git diff --check` erfolgreich.
- Lint nicht erneut ausgeführt: der dokumentierte bestehende Theme-NewApi-Fehler
  ist durch diese reine Bild-/Versionsänderung unverändert.
- Update-Abruf über die bestehende App-Funktion benötigt den hochgeladenen
  `docs/index.html`-Stand 144 und `Privat/BarcodeAudiScanner_ver144.apk`.
  Prüfung der tatsächlichen Installation auf einem Gerät steht aus.
