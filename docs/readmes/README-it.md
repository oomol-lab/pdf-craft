<!-- Content baseline: README-zh-CN.md. Preserve the Chinese README priorities in natural local copy; keep API examples accurate. -->
<div align="center">
  <img src="../images/pdf-craft-readme-banner-v1.png" alt="PDF Craft — Trasforma i libri scansionati in testo da leggere e modificare." width="100%" />
  <p><a href="../../README.md">English</a> | <a href="README-zh-CN.md">简体中文</a> | <a href="README-zh-TW.md">繁體中文</a> | <a href="README-ja.md">日本語</a> | <a href="README-ko.md">한국어</a> | <a href="README-ru.md">Русский</a> | <a href="README-fr.md">Français</a> | <a href="README-es.md">Español</a> | <a href="README-de.md">Deutsch</a> | <strong>Italiano</strong></p>
  <p>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/v/pdf-craft.svg?color=AD493B" alt="PyPI" /></a>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/pyversions/pdf-craft.svg" alt="Python" /></a>
    <a href="https://github.com/oomol-lab/pdf-craft/actions/workflows/merge-build.yml"><img src="https://img.shields.io/github/actions/workflow/status/oomol-lab/pdf-craft/merge-build.yml" alt="CI" /></a>
    <a href="../../LICENSE"><img src="https://img.shields.io/github/license/oomol-lab/pdf-craft" alt="MIT" /></a>
    <a href="https://pdfcraft.ai/it-IT/docs/getting-started/mcp/"><img src="https://img.shields.io/badge/MCP-ready-111827" alt="MCP ready" /></a>
    <a href="https://pdfcraft.ai/openapi.json"><img src="https://img.shields.io/badge/OpenAPI-3.0.3-6BA539" alt="OpenAPI 3.0.3" /></a>
  </p>
  <p>
    <a href="https://trendshift.io/repositories/15538"><img src="https://trendshift.io/api/badge/repositories/15538" alt="PDF Craft | GitHub Trending on Trendshift" width="250" height="55" /></a>
  </p>
  <p>
    <a href="https://pdfcraft.ai/pdf-craft/"><strong>Converti PDF online</strong></a> ·
    <a href="https://pdfcraft.ai/it-IT/download/"><strong>App Desktop e iOS</strong></a> ·
    <a href="#quick-start"><strong>Guida rapida Python</strong></a> ·
    <a href="#documentation"><strong>Documentazione</strong></a>
  </p>
</div>

PDF Craft è una libreria Python per libri scansionati, articoli accademici e documenti tecnici. Converte i PDF scansionati in Markdown facile da modificare o in EPUB comodi da leggere. Può anche tradurre il contenuto di PDF ed EPUB in altre lingue, creare EPUB con la sola traduzione o con testo bilingue e inserire la traduzione nelle pagine del PDF originale. Riconosce testo, capitoli, indice, note a piè di pagina, tabelle, formule e immagini per rendere il contenuto delle scansioni ricercabile, modificabile e leggibile.

<table>
  <tr>
    <td width="33.33%" align="center"><img src="../images/deployment-options/pdfcraft-cloud.svg" alt="PDF Craft Cloud" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/self-hosted.svg" alt="Self-hosted" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/api-mcp.svg" alt="API &amp; MCP" width="140"></td>
  </tr>
  <tr>
    <td width="33.33%" valign="top">Nessuna GPU o configurazione locale richiesta. Converti PDF scansionati in EPUB o Markdown e traduci interi libri online a consumo.</td>
    <td width="33.33%" valign="top">Esegui in locale con <code>pip install pdf-craft</code> mantenendo il controllo su modelli OCR, provider LLM e file.</td>
    <td width="33.33%" valign="top">Integra OCR e traduzione PDF/EPUB in Claude, Cursor o nelle tue app tramite API REST ospitata e server MCP remoto.</td>
  </tr>
  <tr>
    <td width="33.33%" align="center">🚀 <a href="https://pdfcraft.ai/it-IT/pdf-craft/"><strong>PDF Craft Online</strong></a></td>
    <td width="33.33%" align="center"><a href="#quick-start"><strong>Self-host</strong></a></td>
    <td width="33.33%" align="center"><a href="https://pdfcraft.ai/it-IT/docs/getting-started/mcp/"><strong>Documenti API e MCP</strong></a></td>
  </tr>
</table>

Usa PDF Craft Online per [convertire PDF in EPUB](https://pdfcraft.ai/it-IT/pdf-craft/), [tradurre PDF scansionati](https://pdfcraft.ai/it-IT/pdf-translator/) o [tradurre EPUB bilingue](https://pdfcraft.ai/it-IT/epub-translator/), oppure guarda risultati reali negli [Esempi di conversione](https://pdfcraft.ai/it-IT/library/).

Preferisci un'app di lettura nativa? Scarica il client ufficiale **PDF Craft** (di OOMOL) per [Windows e macOS](https://pdfcraft.ai/it-IT/download/) o [iOS e iPadOS su App Store](https://apps.apple.com/app/pdf-craft/id6758322244) per la lettura locale su desktop, iPhone e iPad (la cronologia di lettura resta sul dispositivo), condividendo cronologia delle conversioni e saldo crediti tra Web, desktop e iOS.

## Converti subito online, senza installare nulla

Hai un PDF scansionato da modificare in Markdown o da leggere come EPUB? Con **[PDF Craft Online · pdfcraft.ai](https://pdfcraft.ai/pdf-craft/)** carichi il file dal browser, avvii la conversione e scarichi il risultato quando è pronto. Non devi installare Python, configurare CUDA, cercare un servizio OCR o inserire chiavi API.

PDF Craft Online è il servizio online ufficiale di questo progetto open source. Usalo per convertire direttamente i tuoi file; se vuoi integrare la conversione nella tua app o eseguire OCR sul tuo computer, usa la libreria Python descritta qui sotto.

**[Carica il tuo PDF e convertilo online →](https://pdfcraft.ai/pdf-craft/)**

[![Interfaccia di conversione di PDF Craft Online in inglese: fai clic per caricare un PDF](../images/website-en.png)](https://pdfcraft.ai/pdf-craft/)

## Esempi di conversione

**Markdown: per modificare, cercare ed elaborare i contenuti.**

![Esempio da PDF a Markdown in inglese](../images/pdf2md-en.png)

**EPUB: per leggere con un lettore di ebook.**

![Esempio da PDF a EPUB in inglese](../images/pdf2epub-en.png)

Il risultato dipende dalla qualità della scansione, dall’impaginazione e dal modello OCR. Controlla un documento rappresentativo prima di elaborare una raccolta più ampia.

**Vuoi vedere il risultato con il tuo file? [Carica un PDF e convertilo in Markdown o EPUB →](https://pdfcraft.ai/pdf-craft/)**

## Funzionalità

| Obiettivo | Cosa offre PDF Craft |
| --- | --- |
| Modificare libri scansionati | PDF → Markdown, con testo e file delle immagini |
| Leggere su un lettore di ebook | PDF → EPUB, con metadati del libro e indice |
| Leggere libri in un’altra lingua | Traduzione durante la conversione o di un EPUB esistente; modalità con sola traduzione o testo bilingue |
| Creare un PDF tradotto | Traduzione del testo estratto e inserimento nelle pagine originali |
| Integrare la conversione in un’app | API Python e file di estrazione riutilizzabili per successive elaborazioni o traduzioni |

## Scegli come usarlo

| Modalità | Per chi | Requisiti |
| --- | --- | --- |
| **[Conversione online](https://pdfcraft.ai/pdf-craft/)** | Caricare un file e scaricare Markdown o EPUB | Un browser; nessuna installazione di Python o configurazione OCR |
| **Python + OCR remoto** | Sviluppatori che non eseguono i modelli in locale | Python, Poppler, URL e credenziali di un servizio OCR compatibile |
| **Python + OCR locale** | Sviluppatori con una GPU NVIDIA | Python, Poppler, CUDA, VRAM sufficiente e file dei modelli |

L’OCR remoto invia le pagine al servizio configurato e non richiede CUDA in locale. L’OCR locale viene eseguito sul tuo computer; se usi un LLM remoto per tradurre o analizzare l’indice, i contenuti corrispondenti vengono comunque inviati a quel servizio.

<a id="quick-start"></a>

## Guida rapida a Python

Questo esempio converte un PDF in Markdown con OCR remoto. Prepara **Python 3.11–3.13, Poppler e una configurazione funzionante per un servizio compatibile con DeepSeek OCR**. Consulta la [guida all’installazione](../en/INSTALLATION.md) per configurare Poppler. Le guide dettagliate collegate da questa pagina sono in inglese.

> Vuoi solo convertire un file, senza configurare un ambiente di sviluppo o un servizio OCR? [Usa PDF Craft Online](https://pdfcraft.ai/pdf-craft/) e carica il PDF dal browser.

### 1. Installa

```bash
python -m pip install pdf-craft
```

### 2. Converti un PDF

Inserisci `input.pdf` nella directory da cui esegui lo script. Sostituisci URL, chiave API e nome del modello con quelli del tuo servizio:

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

`https://example.com/v1` è un segnaposto, non un endpoint funzionante. Usa un servizio compatibile che fornisca effettivamente il modello OCR. Per altri modelli, consulta la [configurazione OCR](../en/OCR_BACKENDS.md). Se non hai ancora un servizio OCR, puoi convertire i tuoi file con [PDF Craft Online](https://pdfcraft.ai/pdf-craft/).

Al termine, apri `output.md`. I documenti con immagini generano anche file di risorse: conservali insieme al Markdown quando lo sposti o lo condividi.

### 3. Crea un EPUB

Riutilizza l’istanza `craft` configurata sopra e sostituisci l’ultima riga con:

```python
craft.convert_pdf_to_epub("input.pdf", "output.epub")
```

Apri `output.epub` con un lettore EPUB. Per titolo, autore e opzioni di output, consulta [Conversione e traduzione PDF](../en/PDF_TRANSLATION.md). Per problemi di installazione o esecuzione, consulta [Risoluzione dei problemi](../en/TROUBLESHOOTING.md).

Per i metadati bibliografici dell’EPUB, attiva l’estrazione tramite OCR delle pagine iniziali e configura un LLM separato per i metadati. PDF Craft accetta solo valori verificabili nel testo riconosciuto. Le proprietà del file PDF completano i campi mancanti, senza mai sostituire le informazioni stampate nel libro.

## Traduzione e riutilizzo dell’estrazione

**Traduci libri.** Fornisci un `XMLTranslator` durante la conversione da PDF a Markdown o EPUB, oppure traduci direttamente un EPUB esistente. La traduzione usa un LLM di testo separato; OCR e traduzione si configurano indipendentemente. Negli EPUB puoi sostituire l’originale o aggiungere la traduzione per una lettura bilingue.

**Crea un PDF tradotto.** Estrai i contenuti, traducili e inserisci la traduzione nelle pagine originali. Servono anche Ghostscript e font locali adatti. Controlla l’impaginazione in base al testo originale e alla traduzione.

**Estrai una volta, riutilizza in seguito.** Salva un file `.pcex` per generare documenti, tradurre o elaborare i contenuti su un altro computer. Riutilizza l’istanza `craft` configurata:

```python
craft.convert_pdf_to_markdown(
    "input.pdf",
    "output.md",
    extraction_path="book.pcex",
)
```

Consulta [Conversione e traduzione PDF](../en/PDF_TRANSLATION.md), [Traduzione EPUB](../en/EPUB_TRANSLATION.md) e il [riferimento al formato `.pcex`](../en/PCEX_FORMAT.md).

## OCR e requisiti di esecuzione

PDF Craft supporta **DeepSeek OCR, DeepSeek OCR 2 e Unlimited OCR**, ciascuno con configurazioni locali e remote.

L’installazione standard supporta l’OCR remoto. Per l’OCR locale, installa le dipendenze aggiuntive:

```bash
python -m pip install "pdf-craft[local]"
```

L’esecuzione locale richiede anche una versione di PyTorch compatibile con CUDA, VRAM sufficiente e file dei modelli. Per impostazione predefinita, i modelli vengono scaricati da Hugging Face; puoi anche scaricarli in anticipo e caricarli localmente. Le impostazioni predefinite e i requisiti variano: consulta la [configurazione OCR](../en/OCR_BACKENDS.md).

**Il supporto delle lingue dipende dalla fase di elaborazione.** Le lingue del README indicano quelle della documentazione. Il riconoscimento dipende dal modello OCR; la traduzione dipende dal traduttore e dal LLM di testo. Il parametro EPUB `label_language` seleziona solo le etichette fisse (`zh` / `en`), con l’inglese come valore predefinito e di ripiego; non limita le lingue del contenuto o della traduzione. Consulta il [riferimento API](../en/API_REFERENCE.md).

<a id="documentation"></a>

## Documentazione

Le seguenti guide dettagliate sono in inglese.

| Attività | Guida |
| --- | --- |
| Installare dipendenze di sistema e configurare la GPU locale | [Installazione](../en/INSTALLATION.md) |
| Configurare modelli, servizi remoti e cache | [Configurazione OCR](../en/OCR_BACKENDS.md) |
| Convertire PDF, creare EPUB e generare PDF tradotti | [Conversione e traduzione PDF](../en/PDF_TRANSLATION.md) |
| Tradurre EPUB esistenti e configurare l’output bilingue | [Traduzione EPUB](../en/EPUB_TRANSLATION.md) |
| Consultare parametri, tipi e metodi | [Riferimento API](../en/API_REFERENCE.md) |
| Salvare o scambiare i risultati dell’estrazione | [Formato `.pcex`](../en/PCEX_FORMAT.md) |
| Risolvere problemi di installazione e conversione | [Risoluzione dei problemi](../en/TROUBLESHOOTING.md) |

## Segnalazioni e contributi

Segnala problemi o suggerimenti nelle [Issues](https://github.com/oomol-lab/pdf-craft/issues). Per problemi di conversione, includi la versione del pacchetto, il tipo di configurazione OCR, i log degli errori e un file minimo condivisibile pubblicamente. Rimuovi prima credenziali e contenuti privati.

Sono benvenute le [Pull Requests](https://github.com/oomol-lab/pdf-craft/pulls) che migliorano codice, documentazione e traduzioni. Usa il README in cinese semplificato come riferimento per i contenuti. Adatta il testo ai lettori di ogni lingua, mettendo in evidenza la conversione online e la traduzione e mantenendo accurati gli esempi delle API.

Se PDF Craft ti è utile, una Star aiuta altre persone a scoprirlo.

## Progetti correlati

[Wiki Graph](https://github.com/oomol-lab/wiki-graph) trasforma i libri EPUB o Markdown convertiti in riassunti strutturati, topologie dei capitoli e grafi di conoscenza.

## Licenza e ringraziamenti

PDF Craft utilizza la [licenza MIT](../../LICENSE). Le dipendenze di terze parti e i modelli OCR selezionati mantengono le proprie licenze.

Grazie a [DeepSeek OCR](https://github.com/deepseek-ai/DeepSeek-OCR), [DeepSeek OCR 2](https://github.com/deepseek-ai/DeepSeek-OCR-2), [Unlimited OCR](https://github.com/baidu/Unlimited-OCR), [doc-page-extractor](https://github.com/Moskize91/doc-page-extractor), [pyahocorasick](https://github.com/WojciechMula/pyahocorasick) e agli altri progetti open source che rendono possibile PDF Craft.

<!-- community-footer:start -->

## Collaboratori

Grazie a tutte le persone che hanno contribuito a PDF Craft. Sono benvenuti miglioramenti al codice, alla documentazione e alle traduzioni.

[![Collaboratori di PDF Craft](https://contrib.rocks/image?repo=oomol-lab/pdf-craft)](https://github.com/oomol-lab/pdf-craft/graphs/contributors)

## Star History

<!-- star-history:start -->
<a href="https://www.star-history.com/#oomol-lab/pdf-craft&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date&amp;theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
    <img alt="Andamento delle stelle di PDF Craft" src="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
  </picture>
</a>
<!-- star-history:end -->
<!-- community-footer:end -->
