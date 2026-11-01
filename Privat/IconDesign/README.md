# LGI-Logo – verbindliches Original

`lgi-original.png` stammt unverändert aus `LGI_Logo_Original_Codex.zip` des Nutzers
(1536 × 1536). SHA-256:
`aeef359deec37f783c51138cc77b45d545d0c95ea4733ed6fad54a0ea9587c9c`.
`barcode-gloss-master.png` ist aus Kompatibilitätsgründen eine identische Kopie.
Kein generatives Nachzeichnen, keine alte Audi-Vorlage.

Export: `python3 -m pip install Pillow`, dann `python3 Privat/IconDesign/export-icons.py`.
Windows: `py -3 -m pip install Pillow`, dann `Privat/IconDesign/export-icons.ps1`.
Alternativ unter Linux `bash Privat/IconDesign/export-icons.sh`.

Lanczos-Skalierung erhält Seitenverhältnis, Farben und schwarzen Hintergrund.
Für Version 144 wird nur der äußere schwarze Leerraum der Originaldatei
(100 Pixel je Seite) vor dem Export entfernt; Silberrahmen und Motiv bleiben vollständig erhalten.
Legacy-Icons: 48/72/96/144/192 px. Adaptive Vordergründe: 108/162/216/324/432 px.
Der adaptive Inhalt nutzt 72 dp des 108-dp-Vordergrunds und füllt damit den
Launcher-Ausschnitt. Runde und maskierbare Icons nutzen die volle Bildfläche.
Systemmasken dürfen die dekorativen äußeren Rahmenecken beschneiden; Barcode
und LGI-Schrift bleiben zentral und sichtbar. Die vorherige doppelte
Verkleinerung entfällt.
`icon-vorschau.png` zeigt das Original und eine runde Maske. Freigabekarten
behalten vorhandenen Text und Rahmen; die alte Logo-Fläche wird vollständig
mit dem neuen Original auf schwarzem Hintergrund ersetzt. Fremdprojektbilder
bleiben erhalten. Anschließend Gradle ausführen, um `docs/` zu synchronisieren.
