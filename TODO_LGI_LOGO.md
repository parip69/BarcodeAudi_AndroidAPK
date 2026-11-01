# LGI-Logo-Austausch – 2026-11-01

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
