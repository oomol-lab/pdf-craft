<!-- Content baseline: README-zh-CN.md. Preserve the Chinese README priorities in natural local copy; keep API examples accurate. -->
<div align="center">
  <img src="../images/pdf-craft-readme-banner-v1.png" alt="PDF Craft — Gescannte Bücher wieder als lesbaren und bearbeitbaren Text nutzen." width="100%" />
  <p><a href="../../README.md">English</a> | <a href="README-zh-CN.md">简体中文</a> | <a href="README-zh-TW.md">繁體中文</a> | <a href="README-ja.md">日本語</a> | <a href="README-ko.md">한국어</a> | <a href="README-ru.md">Русский</a> | <a href="README-fr.md">Français</a> | <a href="README-es.md">Español</a> | <strong>Deutsch</strong> | <a href="README-it.md">Italiano</a></p>
  <p>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/v/pdf-craft.svg?color=AD493B" alt="PyPI" /></a>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/pyversions/pdf-craft.svg" alt="Python" /></a>
    <a href="https://github.com/oomol-lab/pdf-craft/actions/workflows/merge-build.yml"><img src="https://img.shields.io/github/actions/workflow/status/oomol-lab/pdf-craft/merge-build.yml" alt="CI" /></a>
    <a href="../../LICENSE"><img src="https://img.shields.io/github/license/oomol-lab/pdf-craft" alt="MIT" /></a>
    <a href="https://pdfcraft.ai/de-DE/docs/getting-started/mcp/"><img src="https://img.shields.io/badge/MCP-ready-111827" alt="MCP ready" /></a>
    <a href="https://pdfcraft.ai/openapi.json"><img src="https://img.shields.io/badge/OpenAPI-3.0.3-6BA539" alt="OpenAPI 3.0.3" /></a>
  </p>
  <p>
    <a href="https://trendshift.io/repositories/15538"><img src="https://trendshift.io/api/badge/repositories/15538" alt="PDF Craft | GitHub Trending on Trendshift" width="250" height="55" /></a>
  </p>
  <p>
    <a href="https://pdfcraft.ai/pdf-craft/"><strong>PDFs online konvertieren</strong></a> ·
    <a href="https://pdfcraft.ai/de-DE/download/"><strong>Desktop- &amp; iOS-App</strong></a> ·
    <a href="#quick-start"><strong>Python-Schnellstart</strong></a> ·
    <a href="#documentation"><strong>Dokumentation</strong></a>
  </p>
</div>

PDF Craft ist eine Python-Bibliothek für gescannte Bücher, wissenschaftliche Artikel und technische Dokumente. Sie wandelt gescannte PDFs in bearbeitbares Markdown oder gut lesbare EPUBs um. Außerdem übersetzt sie Inhalte aus PDF- und EPUB-Dateien in andere Sprachen, erstellt übersetzte oder zweisprachige EPUBs und schreibt Übersetzungen auf die ursprünglichen PDF-Seiten zurück. Dabei erkennt sie Fließtext, Kapitel, Inhaltsverzeichnisse, Fußnoten, Tabellen, Formeln und Bilder, damit du den Inhalt durchsuchen, bearbeiten und lesen kannst.

<table>
  <tr>
    <td width="33.33%" align="center"><img src="../images/deployment-options/pdfcraft-cloud.svg" alt="PDF Craft Cloud" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/self-hosted.svg" alt="Self-hosted" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/api-mcp.svg" alt="API &amp; MCP" width="140"></td>
  </tr>
  <tr>
    <td width="33.33%" valign="top">Kein GPU- oder Modell-Setup nötig. Wandle gescannte PDFs online in EPUB oder Markdown um und übersetze ganze Bücher per Pay-as-you-go.</td>
    <td width="33.33%" valign="top">Lokal mit <code>pip install pdf-craft</code> ausführen und volle Kontrolle über OCR-Modelle, LLM-Anbieter und Dateien behalten.</td>
    <td width="33.33%" valign="top">Binde PDF-OCR und Buchübersetzung über gehostete REST-API und Remote-MCP-Server in Claude, Cursor oder eigene Apps ein.</td>
  </tr>
  <tr>
    <td width="33.33%" align="center">🚀 <a href="https://pdfcraft.ai/de-DE/pdf-craft/"><strong>PDF Craft Online</strong></a></td>
    <td width="33.33%" align="center"><a href="#quick-start"><strong>Selbst hosten</strong></a></td>
    <td width="33.33%" align="center"><a href="https://pdfcraft.ai/de-DE/docs/getting-started/mcp/"><strong>API- &amp; MCP-Doku</strong></a></td>
  </tr>
</table>

Nutze PDF Craft Online für [PDF-zu-EPUB-Konvertierung](https://pdfcraft.ai/de-DE/pdf-craft/), [PDF-Übersetzung](https://pdfcraft.ai/de-DE/pdf-translator/) oder [zweisprachige EPUB-Übersetzung](https://pdfcraft.ai/de-DE/epub-translator/), oder prüfe echte Ergebnisse in den [Konvertierungsbeispielen](https://pdfcraft.ai/de-DE/library/).

Lieber eine native Lese-App? Lade den offiziellen **PDF Craft**-Client (von OOMOL) für [Windows & macOS](https://pdfcraft.ai/de-DE/download/) oder [iOS & iPadOS im App Store](https://apps.apple.com/app/pdf-craft/id6758322244) herunter – für lokales Lesen auf Desktop, iPhone und iPad (der Leseverlauf bleibt auf dem jeweiligen Gerät) bei gemeinsamem Guthaben und Konvertierungsverlauf über alle Geräte hinweg.

## Direkt im Browser konvertieren — ohne Installation

Du möchtest eine gescannte PDF als Markdown bearbeiten oder als EPUB lesen? Mit **[PDF Craft Online · pdfcraft.ai](https://pdfcraft.ai/pdf-craft/)** lädst du die Datei im Browser hoch, startest die Konvertierung und lädst das Ergebnis herunter, sobald es fertig ist. Du musst weder Python installieren noch CUDA einrichten, einen OCR-Anbieter suchen oder einen API-Schlüssel konfigurieren.

PDF Craft Online ist der offizielle Onlinedienst dieses Open-Source-Projekts. Nutze ihn, um deine Dateien direkt zu konvertieren. Wenn du die Konvertierung in eine eigene Anwendung integrieren oder OCR auf deinem Rechner ausführen möchtest, verwende die unten beschriebene Python-Bibliothek.

**[PDF hochladen und online konvertieren →](https://pdfcraft.ai/pdf-craft/)**

[![Konvertierungsoberfläche von PDF Craft Online auf Englisch — zum Hochladen einer PDF anklicken](../images/website-en.png)](https://pdfcraft.ai/pdf-craft/)

## Beispiele für die Konvertierung

**Markdown: Inhalte bearbeiten, durchsuchen und weiterverarbeiten.**

![Beispiel PDF zu Markdown auf Englisch](../images/pdf2md-en.png)

**EPUB: Bücher in einem E-Book-Reader lesen.**

![Beispiel PDF zu EPUB auf Englisch](../images/pdf2epub-en.png)

Das Ergebnis hängt von Scanqualität, Seitenlayout und OCR-Modell ab. Prüfe ein repräsentatives Dokument, bevor du eine größere Sammlung verarbeitest.

**Wie sieht das Ergebnis mit deiner Datei aus? [PDF hochladen und in Markdown oder EPUB konvertieren →](https://pdfcraft.ai/pdf-craft/)**

## Funktionen

| Dein Ziel | PDF Craft bietet |
| --- | --- |
| Gescannte Bücher bearbeiten | PDF → Markdown mit Text und Bilddateien |
| In einem E-Book-Reader lesen | PDF → EPUB mit Buchmetadaten und Inhaltsverzeichnis |
| Bücher in einer anderen Sprache lesen | Übersetzung während der Konvertierung oder eines vorhandenen EPUB; rein übersetzte und zweisprachige Ausgabe |
| Eine übersetzte PDF erstellen | Extrahierten Text übersetzen und auf die ursprünglichen Seiten zurückschreiben |
| Konvertierung in eine Anwendung integrieren | Python-APIs und wiederverwendbare Extraktionsdateien für spätere Ausgabe oder Übersetzung |

## Nutzungsart wählen

| Variante | Geeignet für | Voraussetzungen |
| --- | --- | --- |
| **[Online konvertieren](https://pdfcraft.ai/pdf-craft/)** | Datei hochladen und Markdown oder EPUB herunterladen | Ein Browser; keine Python-Installation oder OCR-Konfiguration |
| **Python + Remote-OCR** | Entwickler ohne lokale Ausführung der OCR-Modelle | Python, Poppler, URL und Zugangsdaten eines kompatiblen OCR-Dienstes |
| **Python + lokale OCR** | Entwickler mit eigener NVIDIA-GPU | Python, Poppler, CUDA, ausreichend VRAM und Modelldateien |

Remote-OCR sendet Seiten an den konfigurierten Dienst und benötigt lokal kein CUDA. Lokale OCR läuft auf deinem Rechner. Wenn du ein entferntes LLM für Übersetzung oder Inhaltsverzeichnisanalyse verwendest, werden die betreffenden Inhalte dennoch an diesen Dienst gesendet.

<a id="quick-start"></a>

## Python-Schnellstart

Dieses Beispiel konvertiert eine PDF mit Remote-OCR in Markdown. Du brauchst **Python 3.11–3.13, Poppler und eine funktionierende Konfiguration für einen DeepSeek-OCR-kompatiblen Dienst**. Die [Installationsanleitung](../en/INSTALLATION.md) beschreibt die Einrichtung von Poppler. Die hier verlinkten ausführlichen Anleitungen sind auf Englisch.

> Du möchtest nur eine Datei konvertieren, ohne Entwicklungsumgebung oder OCR-Dienst einzurichten? [Nutze PDF Craft Online](https://pdfcraft.ai/pdf-craft/) und lade deine PDF im Browser hoch.

### 1. Installieren

```bash
python -m pip install pdf-craft
```

### 2. PDF konvertieren

Lege `input.pdf` in das Verzeichnis, aus dem du das Skript ausführst. Ersetze URL, API-Schlüssel und Modellname durch die Angaben deines Dienstes:

```python
from pdf_craft import DeepSeekOCRVendorConfig, PDFCraft, PDFOptions

craft = PDFCraft(
    pdf=PDFOptions(
        ocr=DeepSeekOCRVendorConfig(
            base_url="https://example.com/v1",
            api_key="your-api-key",
            model="deepseek-ocr",
        ),
    ),
)

craft.convert_pdf_to_markdown("input.pdf", "output.md")
```

`https://example.com/v1` ist ein Platzhalter, kein funktionierender Endpunkt. Verwende einen kompatiblen Dienst, der das OCR-Modell tatsächlich bereitstellt. Andere Modelle findest du unter [OCR-Konfiguration](../en/OCR_BACKENDS.md). Wenn du noch keinen OCR-Dienst hast, kannst du deine Dateien mit [PDF Craft Online](https://pdfcraft.ai/pdf-craft/) konvertieren.

Öffne anschließend `output.md`. Dokumente mit Bildern erzeugen zusätzliche Ressourcendateien. Behalte diese beim Verschieben oder Teilen zusammen mit der Markdown-Datei.

### 3. EPUB erstellen

Verwende die oben konfigurierte `craft`-Instanz und ersetze die letzte Zeile durch:

```python
craft.convert_pdf_to_epub("input.pdf", "output.epub")
```

Öffne `output.epub` in einem EPUB-Reader. Titel, Autor und Ausgabeoptionen sind unter [PDF-Konvertierung und -Übersetzung](../en/PDF_TRANSLATION.md) beschrieben. Bei Installations- oder Laufzeitproblemen hilft die [Fehlerbehebung](../en/TROUBLESHOOTING.md).

Für bibliografische EPUB-Metadaten kannst du die OCR-basierte Metadatenextraktion auf den vorderen Buchseiten aktivieren und ein separates Metadaten-LLM konfigurieren. PDF Craft übernimmt nur Werte, die sich anhand der OCR-Ergebnisse belegen lassen. PDF-Dateieigenschaften ergänzen fehlende Felder, überschreiben aber niemals die im Buch gedruckten Angaben.

## Übersetzung und Wiederverwendung der Extraktion

**Bücher übersetzen.** Übergib bei der Konvertierung von PDF in Markdown oder EPUB einen `XMLTranslator` oder übersetze ein vorhandenes EPUB direkt. Die Übersetzung verwendet ein separates Text-LLM; OCR und Übersetzung werden unabhängig konfiguriert. Bei EPUB kannst du den Originaltext ersetzen oder die Übersetzung zum zweisprachigen Lesen ergänzen.

**Übersetzte PDF erstellen.** Extrahiere und übersetze den Inhalt und schreibe die Übersetzung auf die ursprünglichen Seiten zurück. Dafür werden zusätzlich Ghostscript und geeignete lokale Schriftarten benötigt. Prüfe das Layout anhand von Original und Übersetzung.

**Einmal extrahieren, später wiederverwenden.** Speichere eine `.pcex`-Datei für spätere Ausgabe, Übersetzung oder Verarbeitung auf einem anderen Rechner. Verwende die konfigurierte `craft`-Instanz:

```python
craft.convert_pdf_to_markdown(
    "input.pdf",
    "output.md",
    extraction_path="book.pcex",
)
```

Siehe [PDF-Konvertierung und -Übersetzung](../en/PDF_TRANSLATION.md), [EPUB-Übersetzung](../en/EPUB_TRANSLATION.md) und die [Referenz zum `.pcex`-Format](../en/PCEX_FORMAT.md).

## OCR und Laufzeitvoraussetzungen

PDF Craft unterstützt **DeepSeek OCR, DeepSeek OCR 2 und Unlimited OCR**, jeweils mit lokaler und entfernter Konfiguration.

Die Standardinstallation unterstützt Remote-OCR. Installiere für lokale OCR die zusätzlichen Abhängigkeiten:

```bash
python -m pip install "pdf-craft[local]"
```

Für die lokale Ausführung brauchst du außerdem eine passende PyTorch-Version mit CUDA, ausreichend VRAM und Modelldateien. Modelle werden standardmäßig von Hugging Face heruntergeladen. Du kannst sie vorab herunterladen und lokal laden. Voreinstellungen und Anforderungen unterscheiden sich je nach Modell; siehe [OCR-Konfiguration](../en/OCR_BACKENDS.md).

**Die Sprachunterstützung hängt vom Verarbeitungsschritt ab.** Die README-Sprachen geben die verfügbaren Dokumentationssprachen an. Texterkennung hängt vom OCR-Modell ab, Übersetzung vom Übersetzer und Text-LLM. Der EPUB-Parameter `label_language` wählt nur feste Beschriftungen (`zh` / `en`); Englisch ist Standard und Fallback. Inhalts- und Übersetzungssprachen werden nicht eingeschränkt. Siehe [API-Referenz](../en/API_REFERENCE.md).

<a id="documentation"></a>

## Dokumentation

Die folgenden ausführlichen Anleitungen sind auf Englisch.

| Aufgabe | Anleitung |
| --- | --- |
| Systemabhängigkeiten installieren und lokale GPU einrichten | [Installation](../en/INSTALLATION.md) |
| OCR-Modelle, entfernte Dienste und Modellcache konfigurieren | [OCR-Konfiguration](../en/OCR_BACKENDS.md) |
| PDFs konvertieren, EPUBs erstellen und übersetzte PDFs ausgeben | [PDF-Konvertierung und -Übersetzung](../en/PDF_TRANSLATION.md) |
| Vorhandene EPUBs übersetzen und zweisprachige Ausgabe konfigurieren | [EPUB-Übersetzung](../en/EPUB_TRANSLATION.md) |
| Parameter, Typen und Methoden nachschlagen | [API-Referenz](../en/API_REFERENCE.md) |
| Extraktionsergebnisse speichern oder austauschen | [`.pcex`-Format](../en/PCEX_FORMAT.md) |
| Installations- und Konvertierungsprobleme lösen | [Fehlerbehebung](../en/TROUBLESHOOTING.md) |

## Rückmeldungen und Beiträge

Melde Probleme oder Verbesserungsvorschläge über [Issues](https://github.com/oomol-lab/pdf-craft/issues). Gib bei Konvertierungsproblemen die Paketversion, den OCR-Konfigurationstyp, Fehlerprotokolle und eine minimale, öffentlich teilbare Beispieldatei an. Entferne vorher Zugangsdaten und private Inhalte.

[Pull Requests](https://github.com/oomol-lab/pdf-craft/pulls) zur Verbesserung von Code, Dokumentation und Übersetzungen sind willkommen. Nutze die chinesische README (vereinfacht) als inhaltliche Grundlage. Formuliere für die Leser der jeweiligen Sprache natürlich, stelle Online-Konvertierung und Übersetzung klar heraus und halte die API-Beispiele korrekt.

Wenn PDF Craft dir hilft, macht ein Star das Projekt für andere sichtbarer.

## Verwandte Projekte

[Wiki Graph](https://github.com/oomol-lab/wiki-graph) erstellt aus konvertierten EPUB- oder Markdown-Büchern strukturierte Zusammenfassungen, Kapiteltopologien und Wissensgraphen.

## Lizenz und Danksagung

PDF Craft verwendet die [MIT-Lizenz](../../LICENSE). Für Abhängigkeiten Dritter und ausgewählte OCR-Modelle gelten deren eigene Lizenzen.

Vielen Dank an [DeepSeek OCR](https://github.com/deepseek-ai/DeepSeek-OCR), [DeepSeek OCR 2](https://github.com/deepseek-ai/DeepSeek-OCR-2), [Unlimited OCR](https://github.com/baidu/Unlimited-OCR), [doc-page-extractor](https://github.com/Moskize91/doc-page-extractor), [pyahocorasick](https://github.com/WojciechMula/pyahocorasick) und die weiteren Open-Source-Projekte, die PDF Craft ermöglichen.

<!-- community-footer:start -->

## Mitwirkende

Vielen Dank an alle, die zu PDF Craft beitragen. Verbesserungen an Code, Dokumentation und Übersetzungen sind willkommen.

[![Mitwirkende bei PDF Craft](https://contrib.rocks/image?repo=oomol-lab/pdf-craft)](https://github.com/oomol-lab/pdf-craft/graphs/contributors)

## Star History

<!-- star-history:start -->
<a href="https://www.star-history.com/#oomol-lab/pdf-craft&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date&amp;theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
    <img alt="Entwicklung der Sterne von PDF Craft" src="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
  </picture>
</a>
<!-- star-history:end -->
<!-- community-footer:end -->
