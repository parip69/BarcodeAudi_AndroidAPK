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
Legacy-Icons: 48/72/96/144/192 px. Adaptive Vordergründe: 108/162/216/324/432 px.
Der adaptive Inhalt liegt in einem 46-dp-Quadrat innerhalb des sicheren
66-dp-Kreises; runde und maskierbare Icons verwenden 66 % der Bildfläche.
`icon-vorschau.png` zeigt das Original und eine runde Maske. Freigabekarten
behalten vorhandenen Text und Rahmen; die alte Logo-Fläche wird vollständig
mit dem neuen Original auf schwarzem Hintergrund ersetzt. Fremdprojektbilder
bleiben erhalten. Anschließend Gradle ausführen, um `docs/` zu synchronisieren.
