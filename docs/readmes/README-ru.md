<!-- Content baseline: README-zh-CN.md. Preserve the Chinese README priorities in natural local copy; keep API examples accurate. -->
<div align="center">
  <img src="../images/pdf-craft-readme-banner-v1.png" alt="PDF Craft — Превратите сканы книг в текст для чтения и редактирования." width="100%" />
  <p><a href="../../README.md">English</a> | <a href="README-zh-CN.md">简体中文</a> | <a href="README-zh-TW.md">繁體中文</a> | <a href="README-ja.md">日本語</a> | <a href="README-ko.md">한국어</a> | <strong>Русский</strong> | <a href="README-fr.md">Français</a> | <a href="README-es.md">Español</a> | <a href="README-de.md">Deutsch</a> | <a href="README-it.md">Italiano</a></p>
  <p>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/v/pdf-craft.svg?color=AD493B" alt="PyPI" /></a>
    <a href="https://pypi.org/project/pdf-craft/"><img src="https://img.shields.io/pypi/pyversions/pdf-craft.svg" alt="Python" /></a>
    <a href="https://github.com/oomol-lab/pdf-craft/actions/workflows/merge-build.yml"><img src="https://img.shields.io/github/actions/workflow/status/oomol-lab/pdf-craft/merge-build.yml" alt="CI" /></a>
    <a href="../../LICENSE"><img src="https://img.shields.io/github/license/oomol-lab/pdf-craft" alt="MIT" /></a>
    <a href="https://pdfcraft.ai/ru-RU/docs/getting-started/mcp/"><img src="https://img.shields.io/badge/MCP-ready-111827" alt="MCP ready" /></a>
    <a href="https://pdfcraft.ai/openapi.json"><img src="https://img.shields.io/badge/OpenAPI-3.0.3-6BA539" alt="OpenAPI 3.0.3" /></a>
  </p>
  <p>
    <a href="https://trendshift.io/repositories/15538"><img src="https://trendshift.io/api/badge/repositories/15538" alt="PDF Craft | GitHub Trending on Trendshift" width="250" height="55" /></a>
  </p>
  <p>
    <a href="https://pdfcraft.ai/pdf-craft/"><strong>Конвертировать PDF онлайн</strong></a> ·
    <a href="https://pdfcraft.ai/ru-RU/download/"><strong>Приложения Desktop и iOS</strong></a> ·
    <a href="#quick-start"><strong>Быстрый старт с Python</strong></a> ·
    <a href="#documentation"><strong>Документация</strong></a>
  </p>
</div>

PDF Craft — библиотека Python для сканированных книг, научных статей и технических документов. Она превращает сканированные PDF в удобный для редактирования Markdown или для чтения EPUB. PDF Craft также переводит содержимое PDF и EPUB на другие языки, создаёт EPUB с переводом или с оригиналом и переводом и записывает перевод на исходные страницы PDF. Библиотека распознаёт основной текст, главы, оглавление, сноски, таблицы, формулы и изображения, чтобы содержимое сканов можно было искать, редактировать и читать.

<table>
  <tr>
    <td width="33.33%" align="center"><img src="../images/deployment-options/pdfcraft-cloud.svg" alt="PDF Craft Cloud" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/self-hosted.svg" alt="Self-hosted" width="140"></td>
    <td width="33.33%" align="center"><img src="../images/deployment-options/api-mcp.svg" alt="API &amp; MCP" width="140"></td>
  </tr>
  <tr>
    <td width="33.33%" valign="top">Без GPU и локальной настройки моделей. Конвертируйте сканы PDF в EPUB или Markdown и переводите книги онлайн с оплатой по факту.</td>
    <td width="33.33%" valign="top">Запускайте локально через <code>pip install pdf-craft</code> с полным контролем над OCR-моделями, LLM и файлами.</td>
    <td width="33.33%" valign="top">Подключайте OCR-конвертацию и перевод PDF/EPUB к Claude, Cursor и своим приложениям через REST API и удалённый MCP-сервер.</td>
  </tr>
  <tr>
    <td width="33.33%" align="center">🚀 <a href="https://pdfcraft.ai/ru-RU/pdf-craft/"><strong>PDF Craft Онлайн</strong></a></td>
    <td width="33.33%" align="center"><a href="#quick-start"><strong>Локальный запуск</strong></a></td>
    <td width="33.33%" align="center"><a href="https://pdfcraft.ai/ru-RU/docs/getting-started/mcp/"><strong>Документация API и MCP</strong></a></td>
  </tr>
</table>

Используйте PDF Craft Онлайн для [конвертации PDF в EPUB](https://pdfcraft.ai/ru-RU/pdf-craft/), [перевода сканированных PDF](https://pdfcraft.ai/ru-RU/pdf-translator/) и [двуязычного перевода EPUB](https://pdfcraft.ai/ru-RU/epub-translator/), или посмотрите [Примеры конвертации](https://pdfcraft.ai/ru-RU/library/).

Предпочитаете нативное приложение для чтения? Скачайте официальный клиент **PDF Craft** (от OOMOL) для [Windows и macOS](https://pdfcraft.ai/ru-RU/download/) или [iOS и iPadOS в App Store](https://apps.apple.com/app/pdf-craft/id6758322244) для локального чтения на компьютере, iPhone и iPad (история чтения хранится на устройстве), с общей историей конвертаций и балансом кредитов между веб-версией, десктопом и iOS.

## Конвертируйте прямо в браузере — без установки

Хотите редактировать сканированный PDF в Markdown или читать его как EPUB? Откройте **[PDF Craft Online · pdfcraft.ai](https://pdfcraft.ai/pdf-craft/)**: загрузите файл в браузере, запустите конвертацию и скачайте результат, когда он будет готов. Не нужно устанавливать Python, настраивать CUDA, искать OCR-сервис или вводить ключ API.

PDF Craft Online — официальный онлайн-сервис этого проекта с открытым исходным кодом. Используйте его для конвертации файлов, а библиотеку Python ниже — для интеграции в своё приложение или запуска OCR на своём компьютере.

**[Загрузить PDF и конвертировать онлайн →](https://pdfcraft.ai/pdf-craft/)**

[![Интерфейс конвертации PDF Craft Online на английском — нажмите, чтобы загрузить PDF](../images/website-en.png)](https://pdfcraft.ai/pdf-craft/)

## Примеры конвертации

**Markdown: редактирование, поиск и дальнейшая обработка текста.**

![Пример PDF → Markdown на английском языке](../images/pdf2md-en.png)

**EPUB: чтение в приложениях для электронных книг.**

![Пример PDF → EPUB на английском языке](../images/pdf2epub-en.png)

Результат зависит от качества скана, вёрстки и модели OCR. Проверьте типичный документ перед массовой обработкой.

**Хотите увидеть результат на своём файле? [Загрузите PDF и конвертируйте его в Markdown или EPUB →](https://pdfcraft.ai/pdf-craft/)**

## Возможности

| Задача | Решение |
| --- | --- |
| Редактировать скан книги | PDF → Markdown с текстом и файлами изображений |
| Читать в электронной читалке | PDF → EPUB с метаданными книги и оглавлением |
| Читать на другом языке | Перевод при конвертации или перевод готового EPUB; режимы только перевода и двух языков |
| Получить переведённый PDF | Перевод извлечённого текста с записью на исходные страницы |
| Встроить обработку в приложение | Python API и файлы извлечения для повторного использования |

## Выберите способ использования

| Способ | Для кого | Требования |
| --- | --- | --- |
| **[Онлайн-конвертация](https://pdfcraft.ai/pdf-craft/)** | Загрузить файл и скачать Markdown или EPUB | Браузер; установка Python и настройка OCR-сервиса не нужны |
| **Python + удалённый OCR** | Для разработчиков без локального запуска моделей | Python, Poppler, URL совместимого сервиса и учётные данные |
| **Python + локальный OCR** | Для разработчиков с NVIDIA GPU | Python, Poppler, CUDA, достаточная видеопамять и файлы моделей |

Удалённый OCR отправляет страницы настроенному сервису и не требует локальной CUDA. Локальный OCR работает на вашем компьютере; если для перевода или анализа оглавления используется удалённая LLM, соответствующее содержимое всё равно отправляется этому сервису.

<a id="quick-start"></a>

## Быстрый старт с Python

Пример конвертирует PDF в Markdown через удалённый OCR. Подготовьте **Python 3.11–3.13, Poppler и рабочие настройки сервиса, совместимого с DeepSeek OCR**. См. [руководство по установке](../en/INSTALLATION.md). Подробные руководства по ссылкам на этой странице доступны на английском языке.

> Нужно только конвертировать файл, без настройки среды разработки и OCR-сервиса? [Используйте PDF Craft Online](https://pdfcraft.ai/pdf-craft/) — загрузите PDF прямо в браузере.

### 1. Установка

```bash
python -m pip install pdf-craft
```

### 2. Конвертация PDF

Поместите `input.pdf` в каталог, из которого запускаете скрипт. Замените URL, ключ API и название модели настройками вашего сервиса:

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

`https://example.com/v1` — адрес-заглушка. Укажите совместимый сервис, который действительно предоставляет нужную модель OCR. Другие модели описаны в [настройке OCR](../en/OCR_BACKENDS.md). Если у вас ещё нет OCR-сервиса, файлы можно конвертировать через [PDF Craft Online](https://pdfcraft.ai/pdf-craft/).

После конвертации откройте `output.md`. Если документ содержит изображения, будут созданы и файлы ресурсов. Сохраняйте их вместе с Markdown при переносе или отправке.

### 3. Создание EPUB

Используйте настроенный выше экземпляр `craft` и замените последнюю строку:

```python
craft.convert_pdf_to_epub("input.pdf", "output.epub")
```

Откройте `output.epub` в EPUB-читалке. Название книги, автор и параметры вывода описаны в [конвертации и переводе PDF](../en/PDF_TRANSLATION.md). При проблемах см. [устранение неполадок](../en/TROUBLESHOOTING.md).

Если нужны библиографические метаданные EPUB, включите их извлечение из OCR начальных страниц и настройте отдельную LLM для метаданных. PDF Craft принимает только значения, подтверждённые распознанным текстом. Свойства PDF-файла заполняют недостающие поля, но никогда не заменяют сведения, напечатанные в книге.

## Перевод и повторное использование извлечения

**Перевод книг.** При конвертации PDF в Markdown или EPUB можно передать `XMLTranslator`. Готовый EPUB можно перевести напрямую. Перевод использует отдельную текстовую LLM; OCR и перевод настраиваются независимо. В EPUB можно заменить оригинал переводом либо добавить перевод для двуязычного чтения.

**Переведённый PDF.** Извлеките содержимое, переведите его и запишите перевод на исходные страницы. Дополнительно нужны Ghostscript и подходящие локальные шрифты. Проверьте вёрстку с учётом оригинала и перевода.

**Извлеките один раз, используйте повторно.** Сохраните `.pcex` для дальнейшего формирования документов, перевода или обработки на другом компьютере. Используйте настроенный экземпляр `craft`:

```python
craft.convert_pdf_to_markdown(
    "input.pdf",
    "output.md",
    extraction_path="book.pcex",
)
```

См. [конвертацию и перевод PDF](../en/PDF_TRANSLATION.md), [перевод EPUB](../en/EPUB_TRANSLATION.md) и [формат `.pcex`](../en/PCEX_FORMAT.md).

## OCR и требования к среде

Поддерживаются **DeepSeek OCR, DeepSeek OCR 2 и Unlimited OCR**, каждый с локальной и удалённой конфигурацией. Для удалённого OCR достаточно стандартной установки. Для локального OCR установите дополнительные зависимости:

```bash
python -m pip install "pdf-craft[local]"
```

Также нужны совместимая сборка PyTorch с CUDA, достаточная видеопамять и файлы моделей. По умолчанию модели загружаются с Hugging Face; их можно скачать заранее и читать локально. Пресеты и требования различаются: см. [настройку OCR](../en/OCR_BACKENDS.md).

**Поддержка языков зависит от этапа обработки.** Языки README обозначают доступность документации. Распознавание зависит от модели OCR, перевод — от переводчика и текстовой LLM. Параметр EPUB `label_language` выбирает только фиксированные подписи (`zh` / `en`); по умолчанию и для остальных значений используется английский. Язык содержимого и перевода не ограничивается. См. [справочник API](../en/API_REFERENCE.md).

<a id="documentation"></a>

## Документация

Подробные руководства ниже — на английском языке.

| Задача | Руководство |
| --- | --- |
| Системные зависимости и локальный GPU | [Установка](../en/INSTALLATION.md) |
| Модели, удалённые сервисы и кэш | [Настройка OCR](../en/OCR_BACKENDS.md) |
| Конвертация PDF, создание EPUB и перевод PDF | [Конвертация и перевод PDF](../en/PDF_TRANSLATION.md) |
| Перевод готового EPUB и двуязычный вывод | [Перевод EPUB](../en/EPUB_TRANSLATION.md) |
| Параметры, типы и методы | [Справочник API](../en/API_REFERENCE.md) |
| Хранение и обмен извлечёнными данными | [Формат `.pcex`](../en/PCEX_FORMAT.md) |
| Проблемы установки и конвертации | [Устранение неполадок](../en/TROUBLESHOOTING.md) |

## Обратная связь и участие

Сообщайте об ошибках и предложениях через [Issues](https://github.com/oomol-lab/pdf-craft/issues). Для проблем конвертации приложите версию пакета, тип конфигурации OCR, журнал ошибок и минимальный файл, который можно опубликовать. Предварительно удалите ключи и личные данные.

Приветствуются [Pull Requests](https://github.com/oomol-lab/pdf-craft/pulls) с улучшениями кода, документации и переводов. Используйте README на упрощённом китайском как основу содержания. Пишите естественно для читателей каждого языка, сохраняя акцент на онлайн-конвертации и переводе, а также точность примеров API. Если проект полезен, поставьте Star, чтобы о нём узнали другие.

## Связанные проекты

[Wiki Graph](https://github.com/oomol-lab/wiki-graph) создаёт структурированные краткие изложения, топологию глав и графы знаний из книг в EPUB или Markdown.

## Лицензия и благодарности

PDF Craft распространяется по [лицензии MIT](../../LICENSE). Сторонние зависимости и выбранные модели OCR имеют собственные лицензии.

Благодарим [DeepSeek OCR](https://github.com/deepseek-ai/DeepSeek-OCR), [DeepSeek OCR 2](https://github.com/deepseek-ai/DeepSeek-OCR-2), [Unlimited OCR](https://github.com/baidu/Unlimited-OCR), [doc-page-extractor](https://github.com/Moskize91/doc-page-extractor), [pyahocorasick](https://github.com/WojciechMula/pyahocorasick) и другие проекты с открытым исходным кодом.

<!-- community-footer:start -->

## Участники

Спасибо всем, кто внёс вклад в PDF Craft. Мы рады улучшениям кода, документации и переводов.

[![Участники PDF Craft](https://contrib.rocks/image?repo=oomol-lab/pdf-craft)](https://github.com/oomol-lab/pdf-craft/graphs/contributors)

## Star History

<!-- star-history:start -->
<a href="https://www.star-history.com/#oomol-lab/pdf-craft&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date&amp;theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
    <img alt="История звёзд PDF Craft" src="https://api.star-history.com/svg?repos=oomol-lab/pdf-craft&amp;type=Date" />
  </picture>
</a>
<!-- star-history:end -->
<!-- community-footer:end -->
