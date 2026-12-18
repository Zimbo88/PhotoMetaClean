# JPEG-Kopien mit und ohne HDR

[English](#jpeg-copies-with-and-without-hdr) · 26. November 2026

**Kopien bereinigen** liest bekannte KI-Einträge in JPEG, gewöhnlichem XMP, Extended XMP und einfachen EXIF-Werkzeugfeldern. Der Export kann auch ein eingebettetes C2PA-Manifest aus der Ausgabedatei lösen. Dadurch hat die neue Datei den bisherigen eingebetteten Signaturnachweis nicht mehr. Die App stellt keinen neuen Herkunftsnachweis aus. Das Original und das private Prüfprotokoll bewahren die ursprünglichen Angaben.

- **Gewöhnliches JPEG (SDR).** Die App bearbeitet erkannte Metadatenbereiche, liest die gespeicherte Datei und vergleicht komprimierte Bilddaten, dekodierte Pixel und das ICC-Profil.
- **HDR-JPEG mit unterstützter ISO-Gain-Map.** Die App prüft zusätzlich den MPF-Index, die HDR-Beschreibungen und den zweiten JPEG-Bildstrom. Beim Entfernen von Metadaten können sich Bildpositionen verschieben. Die App berücksichtigt diese Verschiebung. Die gesamte Gain Map muss bytegenau erhalten bleiben.
- **Android- und Apple-Gain-Maps.** Bei den geprüften XMP-Varianten ändert die App ausschließlich Metadaten im Hauptbild an fester Position. Der MPF-Index und das zweite Bild bleiben bytegleich. Für diese Varianten bleiben Dateien mit Herkunftsnachweis oder angehängtem Video im Sorglos-Modus unveränderte Kopien.
- **Widersprüchliche IPTC-Angaben.** Die App darf eine einzelne unsignierte KI-Quellenangabe im Haupt-XMP entfernen, wenn nur die alte IPTC-Prüfsumme beanstandet wurde. IPTC-Daten und Prüfsumme bleiben erhalten. Die Ergebnisliste weist auch nach dem Speichern auf den offenen Widerspruch hin.
- **Extended XMP.** Die App ordnet die Teile anhand von Kennung, Gesamtlänge und Position. Sie prüft die Prüfsumme, entfernt erkannte Firefly-Retuscheneinträge, berechnet die Kennung neu und aktualisiert den Verweis im Hauptpaket. Gewöhnliche Retuschen im selben Arbeitsablauf können damit erhalten bleiben.
- **Privates Prüfprotokoll.** Die JSONL-Datei enthält Eingabe- und Ausgabehashes und die früheren Metadatenbytes. Die Einträge unter `recovery` enthalten die Position in der Ausgabedatei, die Länge der dort geschriebenen Daten und die ursprünglichen Bytes in Base64. In umgekehrter Reihenfolge eingesetzt, ergeben sie zusammen mit der Ausgabedatei das ursprüngliche JPEG. Im Forum bitte nur den Kurzbericht aus der App teilen.
- **Grenzen.** Der vollständig geprüfte Export gilt für unterstützte JPEG-Strukturen. RAW bleibt im Lese- und Kopiermodus. Separat vorliegende C2PA-Dateien, unbekannte Mehrbildstrukturen oder ein verbliebener erkannter KI-Eintrag können den Export verhindern. Ein Plattform-Upload kann weiterhin eine Kennzeichnung auslösen. Für die separate Pixelprüfung in der Analyse siehe [Wasserzeichen](marker.md#wasserzeichen-in-den-bildpunkten).

Die technische Grundlage bilden Adobes XMP-Dateispezifikation, die C2PA-Spezifikation für JPEG und die Dokumentation zu HDR-Bildern mit Gain Map. Android dokumentiert auch Kombinationen von Ultra HDR und ISO 21496-1. Die aktuelle App prüft ihren unterstützten ISO-Aufbau. [Adobe XMP, Teil 3](https://developer.adobe.com/xmp/docs/xmp-specifications/) · [C2PA für JPEG](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html) · [Android HDR-Bildformat](https://developer.android.com/media/platform/hdr-image-format)

Verwende den Export nur, wenn du die erforderlichen Rechte hast. Adobe untersagt für seine generativen Funktionen das Entfernen, Verändern oder Deaktivieren von Content Credentials. Eine Sicherung des Originals erteilt keine vertragliche Freigabe. [Adobe, Abschnitt 6](https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html)

Bei einem lokalen Kontrollversuch enthielten zehn Testkopien denselben absichtlich gesetzten KI-Quelleneintrag. In Version 0.9.0 blieb er in einem von fünf gewöhnlichen JPEGs und in allen fünf HDR-JPEGs erhalten. Version 0.9.1 entfernte den Eintrag in allen zehn Kopien. Bei einem gewöhnlichen Foto blieb die vorhandene IPTC-Warnung sichtbar. Diese Ergebnisse beziehen sich auf diesen Eintrag und die getesteten Dateiaufbauten.

## JPEG copies with and without HDR

**Clean copies** checks recognized AI fields in JPEG, ordinary and extended XMP, and simple EXIF tool fields. The export can detach an embedded C2PA manifest from the output image. The original and the local recovery journal keep the previous record. The exported copy carries no new signed statement.

For ordinary JPEGs the app verifies compressed scans, decoded samples and ICC data. For supported HDR JPEGs it also validates the MPF index and the ISO gain-map descriptors and checks that the complete secondary image is byte-identical. Extended XMP fragments are reassembled, checked and referenced using their updated digest. Recovery records can be applied in reverse order using each output offset, replacement length and original bytes.

For tested Android and Apple XMP gain maps, edits keep the exact image offsets, MPF index and auxiliary JPEG. Files with provenance records or appended video in these layouts are retained in complete-folder mode. If ExifTool already reported a stale IPTC digest, the app can remove a single unsigned source label from the primary XMP. The IPTC data and digest stay intact and the result retains the warning.

An unknown multi-image layout, an external manifest, or a supported AI record still present on read-back can prevent a clean export. Social networks may evaluate other signals. The separate analysis option can [inspect pixels for two watermarks](marker.md#watermarks-in-the-pixels). Keep the full journal private. Use the short in-app report for GitHub Discussions.

Use the export only where you have the necessary rights. Adobe's terms for its generative features prohibit removing, altering or disabling Content Credentials. [Adobe terms](https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html) · [JPEG/XMP](https://developer.adobe.com/xmp/docs/xmp-specifications/) · [C2PA](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html) · [Gain maps](https://developer.android.com/media/platform/hdr-image-format)

In a local control test, all ten test copies carried the same deliberately added AI source label. Version 0.9.0 retained it in one of five ordinary JPEGs and in all five HDR JPEGs. Version 0.9.1 removed it in all ten copies. One ordinary photo retained an existing IPTC warning. The test covers this label and these file layouts.
