# PhotoMetaClean 0.10.0

## Deutsch

Lade das passende Paket unter **Releases** herunter. Die Anwendung selbst braucht kein Konto. [Pakete herunterladen](https://github.com/Zimbo88/PhotoMetaClean/releases)

| Gerät | Paket | So öffnest du die App |
|---|---|---|
| Windows, Intel oder AMD (64 Bit) | PhotoMetaClean-Windows-x86_64.zip | Rechtsklick, „Alle extrahieren“, dann **PhotoMetaClean.exe** doppelklicken. Die Begleitordner werden benötigt. |
| Mac mit Intel-Prozessor | PhotoMetaClean-Mac-Intel.zip | Im Finder entpacken und **PhotoMetaClean.app** öffnen. |
| Mac mit Apple-Chip | PhotoMetaClean-Mac-Apple-Silicon.zip | Im Finder entpacken und **PhotoMetaClean.app** öffnen. |
| Ubuntu oder Debian (x86_64) | PhotoMetaClean-linux-x86_64.tar.gz | Im Dateimanager entpacken und im entpackten Ordner **PhotoMetaClean** doppelklicken. |
| Linux als einzelne Datei | PhotoMetaClean-linux-x86_64.AppImage | In den Dateieigenschaften die Ausführung erlauben und die Datei öffnen. |

Den Prozessortyp findest du im **Apple-Menü → Über diesen Mac**. Steht dort unter **Prozessor** ein Intel-Modell, wähle **Mac-Intel**. Steht dort **Chip** mit dem Namen eines Apple-Chips, wähle **Mac-Apple-Silicon**. [Mac-Modell erkennen](https://support.apple.com/de-de/116943)

Ziehe einen Ordner ins Fenster. **Kopien bereinigen** entfernt unterstützte KI-Metadaten aus JPEG-Kopien, auch bei geprüften HDR-Aufnahmen. Lies den Hinweis zum Herkunftsnachweis vor dem Export. **Sorglos · kompletter Kundenordner** ist voreingestellt und übernimmt auch unveränderte Dateien. **Kopien anzeigen** öffnet den fertigen Ordner **Patch**. **Private Protokolle öffnen** zeigt die Prüfberichte im separaten Ordner **Patch-Protokolle**. Mit **Ausgabeort wählen** kannst du beide Ordner auf einem anderen Laufwerk anlegen. Bei einem Abbruch oder Kopierfehler liegen die bisherigen Ergebnisse im Protokollordner unter **Unvollstaendig**. Für einen Test mit ausschließlich korrigierten Kopien wähle **Nur geänderte Dateien**. Ein Doppelklick auf ein Bild in der Liste zeigt seine Herkunftsangaben.

Ist **Patch** bereits belegt, bekommt die neue Ausgabe einen eigenen Namen, etwa **Patch-2**. Vor einem vollständigen Export prüft die App, ob auf dem gewählten Laufwerk Platz für die Quelldateien ist. Meldet sie Platzmangel, kannst du über **Ausgabeort wählen** ein anderes Laufwerk auswählen.

Für eine Kundenkopie ohne gespeicherte Arbeitsschritte setze vor dem Start das Häkchen **Auch den Bearbeitungsverlauf aus Kopien entfernen**. Die App merkt sich deine Auswahl. Ein Doppelklick auf ein Ergebnis zeigt die Details. [Welche Angaben werden entfernt?](editing-history.md)

Zum Prüfen von Wasserzeichen öffne **Weitere Werkzeuge und Bilddetails → Analyse**, wähle **Bildpunkte auf Wasserzeichen prüfen** und klicke auf **Bilder analysieren**. Die App sucht die Muster von Stable Diffusion v1 und XL im RGB-Hauptbild. Ein fehlender Treffer lässt die Herkunft offen.

Bleibt eine KI-Kennzeichnung nach dem Upload sichtbar, wähle das Bild und klicke auf **KI-Hinweis melden**. Den Kurzbericht kannst du kopieren und im öffentlichen Projektforum einfügen. [Erkennung und Forum](marker.md)

Windows kann einen unbekannten Herausgeber melden. Die Windows-Dateien haben keine Herausgebersignatur. Die Mac-Pakete sind nicht notarisiert. Die SHA-256-Prüfsummen stehen im Downloadbereich. [Apple-Hilfe zum Öffnen von Apps](https://support.apple.com/de-de/102445)

## English

Choose a package from **Releases**. The app itself works offline without an account. [Download packages](https://github.com/Zimbo88/PhotoMetaClean/releases)

Use the Windows-x86_64 ZIP for 64-bit Intel or AMD PCs. Extract the entire archive and double-click **PhotoMetaClean.exe**. On a Mac, open **Apple menu → About This Mac**. If **Processor** lists Intel, choose **PhotoMetaClean-Mac-Intel.zip**. If **Chip** lists an Apple chip, choose **PhotoMetaClean-Mac-Apple-Silicon.zip**. Extract it in Finder and open **PhotoMetaClean.app**. On Ubuntu or Debian x86_64, extract the Linux tar.gz in the file manager and double-click **PhotoMetaClean**, or enable execution in the AppImage’s file properties and open it.

Drag a folder into the window. Click **Clean copies** to remove recognized AI metadata from supported SDR and HDR JPEGs. Read the information about provenance before exporting. The default **Complete customer folder** also includes unchanged files. **Show copies** opens the finished **Patch** folder. **Open private logs** opens the separate **Patch-Protokolle** folder. Use **Choose output** to place both folders on another drive. If you cancel or a copy fails, partial results stay under **Unvollstaendig** in the logs folder. Select **Only changed files** to save corrections alone. Double-click an image row to see its source information.

If **Patch** already exists, the new folder gets its own name, such as **Patch-2**. Before a complete export, the app checks that the drive has room for the source files. If space is low, use **Choose output** to select another drive.

To leave recorded editing steps out of a delivery copy, select **Also remove editing history from copies** before starting. The app remembers your selection. [Supported records](editing-history.md#english)

To check for watermarks, open **More tools and picture details → Analysis**, select **Check pixels for watermarks** and click **Analyze images**. The app searches the primary RGB image for the Stable Diffusion v1 and XL patterns. A missing match leaves the origin open.

If an AI label persists after upload, select the picture and click **Report an AI label**. Copy the preview into a public project discussion. [Detection and forum](marker.md#how-does-photometaclean-recognize-ai-indicators)

Windows may report an unknown publisher. The Windows packages are unsigned and the Mac packages are not notarized. SHA-256 checksums are included with the downloads. [Apple’s guide to opening apps](https://support.apple.com/en-us/102445)
