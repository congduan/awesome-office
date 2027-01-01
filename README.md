# Awesome Office [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of awesome open-source projects for Microsoft Office-compatible software: Word/Excel/PowerPoint suites, format SDKs (.docx/.xlsx/.pptx and legacy .doc/.xls), converters, and AI-powered document intelligence. **Inclusion criterion: projects must read and/or write Microsoft Office document formats — Word (.doc/.docx), Excel (.xls/.xlsx) or PowerPoint (.ppt/.pptx), including the OLE2 compound files that carry them. Projects limited to other formats (ODF-only, whiteboards, rich-text editors, grids, PDF-only) are not included.**

In the AI era, more individuals and organizations are building their own office software. This list collects the best open-source building blocks — from the classic [LibreOffice](https://www.libreoffice.org/) and [ONLYOFFICE](https://github.com/ONLYOFFICE/DocumentServer) to modern AI-native suites and the libraries that read and write `.docx`, `.xlsx`, `.pptx`, and legacy binary formats.

> ⭐ Star counts are approximate, last verified on December 28, 2026.

## Contents

- [Office Suites & Collaborative Workspaces](#office-suites--collaborative-workspaces)
- [Spreadsheet Engines & Excel I/O](#spreadsheet-engines--excel-io)
- [Document Format SDKs & Libraries](#document-format-sdks--libraries)
  - [.NET (incl. Open XML SDK)](#net-incl-open-xml-sdk)
  - [Java](#java)
  - [Python](#python)
  - [JavaScript / TypeScript](#javascript--typescript)
  - [Go / PHP / Rust / C & Others](#go--php--rust--c--others)
- [Document Conversion & Processing](#document-conversion--processing)
- [AI Document Intelligence](#ai-document-intelligence)
- [Legacy / Office 2003 Era Formats](#legacy--office-2003-era-formats)
- [Standards & Specifications](#standards--specifications)
- [Related Awesome Lists](#related-awesome-lists)
- [AI Agent Skills & MCP Servers](#ai-agent-skills--mcp-servers)

---

## Office Suites & Collaborative Workspaces

Full-blown office suites, online editors, and collaborative workspaces.

- [wordcraft](https://github.com/storytold/wordcraft) - An open-source, clean-room reimplementation of Microsoft Word in pure Rust `⭐ 19.8k`
- [gridcraft](https://github.com/storytold/gridcraft) - Open-source clean-room spreadsheet (Microsoft Excel-style) in pure Rust, by the WordCraft team `⭐ 8.4k`
- [deckcraft](https://github.com/storytold/deckcraft) - Open-source clean-room reimplementation of Microsoft PowerPoint in pure Rust, by the WordCraft team `⭐ 5.3k`
- [genoffice](https://github.com/genspark-ai/genoffice) - Free, open-source AI Office suite: Docs, Sheets, Slides editors with a built-in AI agent `⭐ 16.1k`
- [cryptpad](https://github.com/cryptpad/cryptpad) - Collaborative office suite, end-to-end encrypted and open-source. `⭐ 8.2k`
- [DocumentServer](https://github.com/ONLYOFFICE/DocumentServer) - ONLYOFFICE Docs is a free collaborative online office suite comprising viewers and editors for texts, spreadsheets and presentations `⭐ 7.2k`
  - [Euro-Office](https://github.com/Euro-Office/DocumentServer) - Independently maintained AGPL fork of ONLYOFFICE DocumentServer for integrated, self-hosted collaborative office editing `⭐ 1.9k`
- [core](https://github.com/LibreOffice/core) - The LibreOffice core repository (development happens on Gerrit) `⭐ 4.9k`
  - [Libreon](https://github.com/jainiakhil/Libreon) - Offline Android office suite built on LibreOffice and the Collabora Online frontend; opens, edits and saves Word, Excel and PowerPoint files (GPL-3.0) `⭐ 262`
- [online](https://github.com/CollaboraOnline/online) - Issue tracker only. Active development is on Gerrit at https://gerrit.collaboraoffice.com/. `⭐ 3.4k`
- [docx-editor](https://github.com/superdoc/docx-editor) - SuperDoc - Build AI agents that work with DOCX (DOCX Editor, DOCX Agent SDK) `⭐ 1.2k`
- [VibeOffice](https://github.com/tcchen2026/VibeOffice) - Local-first browser office suite that opens, edits and saves DOCX, XLSX and PPTX without a server (Apache-2.0) `⭐ 1.5k`
- [ElyOffice](https://github.com/ELY-Open-Source/ElyOffice) - Ely Office: offline-first desktop apps in Rust and GPUI `⭐ 2.2k`
- [ibisOffice](https://github.com/ibisjp/ibis-office) - Rust and GPUI office suite with GPU rendering, DOCX/XLSX/PPTX editing, desktop and WebAssembly targets, plus MCP (AGPL-3.0 / commercial dual license) `⭐ 857`
- [Kantor](https://github.com/dzulfikar08/kantor) - Native Rust/GPUI desktop suite for DOCX, XLSX and PPTX, with legacy-format imports and a CLI (AGPL-3.0) `⭐ 96`
- [edentext](https://github.com/stffnb/edentext) - Web-based word processor for docx files, private by design `⭐ 706`
- [ElixirOffice](https://github.com/leag1234/ElixirOffice) - Office suite that feels like Microsoft Office (ribbon, shortcuts, layout fidelity); edits `.docx`/`.xlsx`/`.pptx` and OpenDocument via a WebAssembly converter, desktop + self-hosted, derived from ONLYOFFICE `⭐ 1.0k`
- [richdocuments](https://github.com/nextcloud/richdocuments) - 📑 Collabora Online for Nextcloud `⭐ 459`
- [HermesOffice](https://github.com/criptogus/HermesOffice) - Free, open-source AI Office suite (Word, Excel, PowerPoint) `⭐ 651`
- [jitword-sdk](https://github.com/jitOffice/jitword-sdk) - AI Word协同文档SDK，以文档编辑为核心，支持表格和思维导图协同编辑 `⭐ 222`
- [Apache OpenOffice](https://github.com/apache/openoffice) - The original open-source office suite, descendant of StarOffice (development on Apache) `⭐ 1.3k`
- [AbiWord](https://github.com/AbiWord/abiword) - Veteran lightweight word processor from GNOME's early days (official read-only mirror) `⭐ 182`
- [Gnumeric](https://github.com/GNOME/gnumeric) - The GNOME spreadsheet application, known for its calculation accuracy `⭐ 105`
- [Calligra](https://github.com/KDE/calligra) - Office and graphic art suite by KDE (successor of KOffice) `⭐ 212`

## Spreadsheet Engines & Excel I/O

Spreadsheet engines that read and write real Excel files.

- [univer](https://github.com/dream-num/univer) - Office runtime for AI Agents — Spreadsheets, Docs, Slides in one runtime (core OSS; `.xlsx` import/export is a closed-source Pro plugin) `⭐ 32.8k`
- [Luckysheet](https://github.com/dream-num/Luckysheet) - Legacy JavaScript spreadsheet, succeeded by Univer (archived) `⭐ 16.6k`
- [IronCalc](https://github.com/ironcalc/IronCalc) - Main engine of the IronCalc ecosystem `⭐ 4.4k`
- [Grist](https://github.com/gristlabs/grist-core) - Modern relational spreadsheet, the evolution of spreadsheets `⭐ 12.3k`

## Document Format SDKs & Libraries

### .NET (incl. Open XML SDK)

Libraries for reading and writing Open XML (.docx/.xlsx/.pptx) files on .NET.

- [npoi](https://github.com/nissl-lab/npoi) - Read/write Office formats in .NET without Microsoft Office installed `⭐ 6.2k`
- [ClosedXML](https://github.com/ClosedXML/ClosedXML) - ClosedXML is a .NET library for reading, manipulating and writing Excel 2007+ (.xlsx, .xlsm) files. A friendly API over the OpenXML SDK. `⭐ 5.8k`
- [Open-XML-SDK](https://github.com/dotnet/Open-XML-SDK) - Open XML SDK by Microsoft `⭐ 4.6k`
- [ExcelDataReader](https://github.com/ExcelDataReader/ExcelDataReader) - Lightweight and fast library written in C# for reading Microsoft Excel files `⭐ 4.4k`
- [Apache Luovell (incubating)](https://github.com/apache/luovell) - Stream XLSX read/write, fill DOCX templates and convert supported Office files to PDF in .NET; successor to [MiniExcel](https://github.com/mini-software/MiniExcel) (archived) `⭐ 3.7k`
- [EPPlus](https://github.com/EPPlusSoftware/EPPlus) - EPPlus-Excel spreadsheets for .NET `⭐ 2.0k`
- [openmcdf](https://github.com/openmcdf/openmcdf) - Microsoft Compound File Binary (COM Structured Storage) .NET Library `⭐ 399`

### Java

The Java ecosystem for Microsoft documents.

- [docx4j](https://github.com/plutext/docx4j) - JAXB-based Java library for Word docx, Powerpoint pptx, and Excel xlsx files `⭐ 2.4k`
- [poi](https://github.com/apache/poi) - Mirror of Apache POI gitbox. The Java API for Microsoft Documents. `⭐ 2.3k`
- [easyexcel](https://github.com/alibaba/easyexcel) - Alibaba's fast Java Excel tool that avoids memory overflow on large files (archived, succeeded by FastExcel) `⭐ 33.5k`
- [FastExcel (fesod)](https://github.com/apache/fesod) - Apache FastExcel (formerly EasyExcel): process large spreadsheets without memory concerns `⭐ 6.3k`
- [fastexcel](https://github.com/dhatim/fastexcel) - Generate and read big Excel files quickly `⭐ 921`
- [poiji](https://github.com/ozlerhakan/poiji) - Convert XLS and XLSX files to Java objects via annotations (Excel to POJO) `⭐ 529`

### Python

Python libraries for Office formats, including OLE2/Office 97-2003 parsing.

- [xlwings](https://github.com/xlwings/xlwings) - Python↔Excel automation and direct .xlsx read/write without Excel installed `⭐ 3.5k`
- [python-docx](https://github.com/python-openxml/python-docx) - Create and modify Word documents with Python `⭐ 5.8k`
- [XlsxWriter](https://github.com/jmcnamara/XlsxWriter) - A Python module for creating Excel XLSX files. `⭐ 4.0k`
- [python-pptx](https://github.com/scanny/python-pptx) - Create Open XML PowerPoint documents in Python `⭐ 3.6k`
- [python-docx-template](https://github.com/elapouya/python-docx-template) - Use a docx as a jinja2 template `⭐ 2.8k`
- [pyexcel](https://github.com/pyexcel/pyexcel) - One API for reading and writing xls, xlsx, xlsm and csv files `⭐ 1.3k`
- [olefile](https://github.com/decalage2/olefile) - Parse, read and write Microsoft OLE2 files (Structured Storage / Compound File Binary) `⭐ 280`
- [openpyxl](https://foss.heptapod.net/openpyxl/openpyxl) - A Python library to read/write Excel 2010 xlsx/xlsm/xltx/xltm files (developed on GitLab/Heptapod)

### JavaScript / TypeScript

Generate, parse, and render Office documents in the browser or Node.js.

- [SheetJS](https://github.com/SheetJS/sheetjs) - The Spreadsheet Data Toolkit: read, edit and export XLSX/XLS/CSV `⭐ 36.3k`
- [exceljs](https://github.com/exceljs/exceljs) - Excel Workbook Manager `⭐ 15.5k`
- [mammoth.js](https://github.com/mwilliamson/mammoth.js) - Convert Word documents (.docx files) to HTML `⭐ 6.4k`
- [PptxGenJS](https://github.com/gitbrent/PptxGenJS) - Build PowerPoint presentations with JavaScript. Works with Node, React, web browsers, and more. `⭐ 6.5k`
- [docx](https://github.com/dolanmiu/docx) - Easily generate and modify .docx files with JS/TS with a nice declarative API. Works on Node.js and in the browser `⭐ 6.0k`
- [docxtemplater](https://github.com/open-xml-templating/docxtemplater) - Generate docx/pptx/xlsx from templates in Node.js or the browser `⭐ 3.7k`
- [docx-preview](https://github.com/VolodymyrBaydalka/docxjs) - Render .docx documents in the browser (npm: docx-preview) `⭐ 2.2k`
- [node-xlsx](https://github.com/mgcrea/node-xlsx) - NodeJS Excel (XLSX/XLS) file parser & builder `⭐ 3.0k`
- [carbone](https://github.com/carboneio/carbone) - Generate DOCX/XLSX/PPTX reports by injecting JSON into real OOXML templates (source-available license) `⭐ 2.2k`
- [docx-templates](https://github.com/guigrpa/docx-templates) - Fill real .docx templates with embedded JavaScript commands, Node and browser `⭐ 1.1k`
- [xlsx-populate](https://github.com/dtjohnson/xlsx-populate) - Parse and generate .xlsx in JS, preserving existing workbook styles `⭐ 999`
- [vue-office](https://github.com/501351981/vue-office) - Vue component collection to preview Word (.docx), Excel (.xlsx/.xls) and PowerPoint (.pptx) files `⭐ 5.8k`
- [office-open-xml-viewer](https://github.com/yukiyokotani/office-open-xml-viewer) - Canvas-based, read-only DOCX/XLSX/PPTX viewer and headless rendering engines for browser applications (MIT) `⭐ 928`
- [office-engine](https://github.com/p10node/office-engine) - Browser-based viewing and editing of DOCX, XLSX and PPTX; imports legacy DOC/XLS/PPT and OpenDocument into OOXML (MIT) `⭐ 192`

### Go / PHP / Rust / C & Others

Office format libraries across Go, PHP, Rust, C/C++, Swift, and more.

- [excelize](https://github.com/qax-os/excelize) - Go language library for reading and writing Microsoft Excel™ (XLAM / XLSM / XLSX / XLTM / XLTX) spreadsheets `⭐ 21.2k`
- [phpspreadsheet](https://github.com/PHPOffice/PhpSpreadsheet) - A pure PHP library for reading and writing spreadsheet files `⭐ 14.0k`
- [phpword](https://github.com/PHPOffice/PHPWord) - A pure PHP library for reading and writing word processing documents `⭐ 7.6k`
- [xlsx (tealeg)](https://github.com/tealeg/xlsx) - Go library for reading and writing XLSX files (archived; use [excelize](https://github.com/qax-os/excelize)) `⭐ 6.0k`
- [calamine](https://github.com/tafia/calamine) - A pure Rust Excel (xlsx/xls) file reader: rust on metal sheets `⭐ 2.5k`
- [hucre](https://github.com/productdevbook/hucre) - Zero-dependency pure-Rust spreadsheet engine, read & write XLSX `⭐ 2.3k`
- [BetterOffice](https://github.com/openooxml/betteroffice) - Rust-native OOXML engines for DOCX, XLSX and PPTX editing and rendering, with WebAssembly, Python and React APIs (Apache-2.0) `⭐ 465`
- [rust_xlsxwriter](https://github.com/jmcnamara/rust_xlsxwriter) - Rust .xlsx writer with charts, formatting and formulas (by the XlsxWriter author) `⭐ 608`
- [umya-spreadsheet](https://github.com/mathnya/umya-spreadsheet) - Pure-Rust read/modify/write of .xlsx including styles and comments `⭐ 497`
- [QXlsx](https://github.com/QtExcel/QXlsx) - Excel .xlsx reader/writer for Qt/C++ (descendant of QtXlsxWriter) `⭐ 1.5k`
- [libxlsxwriter](https://github.com/jmcnamara/libxlsxwriter) - C library for writing Excel XLSX files `⭐ 1.8k`
- [CoreXLSX](https://github.com/CoreOffice/CoreXLSX) - Excel XLSX format parser in pure Swift `⭐ 906`
- [phppresentation](https://github.com/PHPOffice/PHPPresentation) - A pure PHP library for reading and writing presentations documents `⭐ 1.4k`
- [spout](https://github.com/box/spout) - Fast, scalable PHP reader/writer for XLSX and CSV (archived; use [OpenSpout](https://github.com/openspout/openspout)) `⭐ 4.2k`
- [OpenSpout](https://github.com/openspout/openspout) - Actively maintained fork of Spout for fast, low-memory reading and writing of XLSX, CSV and ODS files in PHP (MIT) `⭐ 1.3k`
- [php-ext-xlswriter](https://github.com/viest/php-ext-xlswriter) - PHP C extension for fast XLSX reading and writing `⭐ 2.4k`

## Document Conversion & Processing

Convert and process office documents between formats.

- [pandoc](https://github.com/jgm/pandoc) - Universal markup converter `⭐ 47.4k`
- [gotenberg](https://github.com/gotenberg/gotenberg) - A developer-friendly API for converting many document formats into PDF files, and more! `⭐ 13.9k`
- [textract](https://github.com/deanmalmgren/textract) - extract text from any document. no muss. no fuss. `⭐ 4.8k`
- [unoserver](https://github.com/unoconv/unoserver) - LibreOffice-based document conversion service successor of unoconv `⭐ 947`

## AI Document Intelligence

AI-era tools that turn office documents into structured, LLM-ready data.

- [markitdown](https://github.com/microsoft/markitdown) - Python tool for converting files and office documents to Markdown. `⭐ 204.9k`
- [MinerU](https://github.com/opendatalab/MinerU) - Transforms Office docs into LLM-ready markdown/JSON `⭐ 87.5k`
- [docling](https://github.com/docling-project/docling) - Get your documents ready for gen AI `⭐ 72.5k`
- [unstructured](https://github.com/Unstructured-IO/unstructured) - Open-source ETL for turning documents into structured data for LLMs `⭐ 16.0k`
- [OpenDocKit](https://github.com/hyeonsang010716/OpenDocKit) - MIT-licensed Python toolkit for extracting structured Markdown from DOCX, XLSX, PPTX, legacy Office and other document formats `⭐ 154`

## Legacy / Office 2003 Era Formats

Tools focused on the pre-OOXML binary formats (.doc, .xls, .ppt, OLE2 Compound File) — all directly Word/Excel/PowerPoint related:

- [Apache POI](https://github.com/apache/poi) - The Java API for Microsoft Documents, including the HWPF/HSSF/XSSF families for 97-2003 binary formats `⭐ 2.3k`
- [olefile](https://github.com/decalage2/olefile) - Parse, read and write Microsoft OLE2 (Compound File Binary) files such as Office 97-2003 documents `⭐ 280`
- [openmcdf](https://github.com/openmcdf/openmcdf) - Microsoft Compound File Binary (COM Structured Storage) .NET library `⭐ 399`
- [ExcelDataReader](https://github.com/ExcelDataReader/ExcelDataReader) - Lightweight and fast C# reader for legacy .xls and .xlsx files `⭐ 4.4k`
- [xlrd](https://github.com/python-excel/xlrd) - Library for developers to extract data from legacy Excel .xls files `⭐ 2.2k`
- [libxls](https://github.com/libxls/libxls) - C/C++ library for reading legacy binary Excel (.xls) files `⭐ 537`
- [jitOffice/doc2docx](https://github.com/jitOffice/doc2docx) - Convert Word 97-2003 binary .doc to OOXML .docx with zero host dependencies
- [catdoc](https://github.com/petewarden/catdoc) - Classic command-line converter for extracting text from MS Word .doc files `⭐ 90`
- [antiword](https://github.com/grobian/antiword) - Free MS Word 97-2003 .doc reader, a Unix classic since 1998 `⭐ 85`
- [wvWare](https://github.com/remram44/wvware) - Library for converting Word 97-2003 .doc to HTML (unofficial mirror of the SourceForge project)

## Standards & Specifications

Official specifications of the document formats that all these projects implement:

- [OOXML (ECMA-376 / ISO 29500)](https://ecma-international.org/publications-and-standards/standards/ecma-376/) - Office Open XML File Formats: the official spec behind .docx, .xlsx and .pptx (free download from ECMA)
- [ISO/IEC 29500 Transitional & Strict](https://www.iso.org/standard/71691.html) - The ISO edition of the OOXML standard
- [MS-OFFCRYPTO](https://learn.microsoft.com/en-us/openspecs/office_file_formats/ms-offcrypto/) - Microsoft's specification of Office binary file (transitional) encryption
- [MS-DOC / MS-XLS / MS-PPT](https://learn.microsoft.com/en-us/openspecs/office_file_formats/ms-doc/) - Microsoft's documented specifications of the legacy Word 97-2003 (.doc), Excel (.xls) and PowerPoint (.ppt) binary formats
- [Compound File Binary Format](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-cfb/) - MS-CFB: the OLE2 / Structured Storage container used by all Office 97-2003 files
- [RTF Spec v1.9.1](https://www.microsoft.com/en-us/download/details.aspx?id=10725) - Rich Text Format specification
- [OOXML Documentation on learn.microsoft.com](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml) - API reference for the Open XML SDK

## Related Awesome Lists

Other curated lists in nearby territory. *(Meta-lists by nature are exempt from the Word/Excel/PPT I/O criterion — they are pointers, not office tools.)*:

- [sindresorhus/awesome](https://github.com/sindresorhus/awesome) - The mother of all awesome lists `⭐ 559.7k`
- [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) - Self-hostable free software, including many office/collaboration tools `⭐ 350.6k`
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - The curated list of MCP servers (has an office/document section) `⭐ 99.7k`

## AI Agent Skills & MCP Servers

Tools that let AI agents (Claude, ChatGPT, Codex, Cursor...) create and edit office documents.
- [kinetideck](https://github.com/claptbyvinny/kinetideck) - Animation-first PowerPoint workspace for AI agents: code-defined timelines compiled to native .pptx animation XML, procedural sound synthesis, and a preview/QA pipeline that runs without PowerPoint `⭐ 1`


### Agent Skills

Reusable skill packages that teach agents how to handle office document formats:

- [anthropics/skills](https://github.com/anthropics/skills) - Official Anthropic Agent Skills repo, including the `docx`, `pptx` and `xlsx` document skills `⭐ 212.9k`

### MCP Servers

Model Context Protocol servers that create and edit real Office files:

- [excel-mcp-server (haris-musa)](https://github.com/haris-musa/excel-mcp-server) - Let AI agents create and edit Excel files with formulas, formatting and charts `⭐ 4.4k`
- [Office-Word-MCP-Server](https://github.com/GongRzhe/Office-Word-MCP-Server) - MCP server for creating, reading and manipulating Word documents (archived) `⭐ 2.1k`
- [Office-PowerPoint-MCP-Server](https://github.com/GongRzhe/Office-PowerPoint-MCP-Server) - MCP server for PowerPoint creation and manipulation (archived) `⭐ 1.9k`
- [excel-mcp-server (negokaz)](https://github.com/negokaz/excel-mcp-server) - MCP server that reads and writes MS Excel data with formula support `⭐ 1.1k`
- [MinerU-Document-Explorer](https://github.com/opendatalab/MinerU-Document-Explorer) - Agent-native knowledge engine with MCP tools for document indexing `⭐ 656`

### Agent-Native Document Tools

- [OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) - Apache-2.0 command-line tool and MCP server for agents to create, inspect, modify and render DOCX, XLSX and PPTX files without Microsoft Office installed `⭐ 34.4k`
- [xberg](https://github.com/xberg-io/xberg) - Polyglot document intelligence with a Rust core: text/metadata extraction for agents `⭐ 9.7k`
- [kordoc](https://github.com/chrisryugj/kordoc) - Parse HWP/HWPX/PDF/Office documents to Markdown; CLI + MCP server `⭐ 3.4k`
- [anymd](https://github.com/SylphxAI/anymd) - Any file (PDF, Word, PowerPoint, Excel) to clean Markdown for AI agents `⭐ 1.1k`

## Contributing

Contributions are welcome! Please open a PR to add projects. Criteria:

1. Open source (permissive or copyleft license)
2. Actively maintained or historically significant (tiny new derivatives of already-listed projects — e.g. forks/ports with no independent track record — are best gathered under the parent project's entry)
3. Must read and/or write real office document formats (Word, Excel, PowerPoint — Open XML, legacy binary, OLE2) — grid/widget-only projects without office format I/O are out of scope

For the weekly automated metadata refresh and candidate-review process, see [Maintenance](maintenance/README.md).

## License

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
