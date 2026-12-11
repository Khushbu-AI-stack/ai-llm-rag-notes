# Chapter 1: Real-World Document Parsing (PDFs, Tables, OCR & Images)

> **Goal:** Understand why **50% of real-world RAG failures happen BEFORE chunking even starts** — and how to parse messy PDFs, multi-column layouts, tables, and charts cleanly.

---

## 1. Garbage In, Garbage Out (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Why Naive PDF Extraction Breaks RAG</h3>
      <p>Real company documents aren't clean plain text—they have <strong>2-column layouts, financial tables, headers/footers, scanned pages, and charts</strong>.</p>
      <ul>
        <li><strong>Naive text dump:</strong> Reads across columns horizontally and flattens table cells into gibberish (<code>"Q4 Rev Dept $4.2M Col2..."</code>). The LLM then answers with wrong numbers!</li>
        <li><strong>Structure-aware parsing:</strong> Uses layout-aware models (<code>Docling</code>, <code>PyMuPDF</code>, <code>Unstructured</code>, or a <strong>Vision LLM</strong>) to output clean <strong>Markdown headings + Markdown tables + chart captions + page numbers</strong>.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Always inspect your parsed Markdown <em>before</em> blaming embeddings or the LLM!</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/08-messy-document-parsing.jpg" alt="Document Parsing: Why Messy PDFs Break RAG" width="100%" />
    </td>
  </tr>
</table>

---

## 2. How to Handle Every Tricky Document Type

| Document Type | What Goes Wrong Naively | Production Solution |
| :--- | :--- | :--- |
| **Tables (PDF / Word)** | Rows & columns merge into unreadable flat text | Convert tables into **Markdown tables** (`\| Col1 \| Col2 \|`) or HTML `<table>`, and keep each table in **one intact chunk** (don't split mid-table!) + add a 1-sentence LLM summary of the table for better retrieval |
| **Multi-Column PDFs** | Line 1 of Col A merges into Line 1 of Col B | Use layout-aware parsers (`Docling`, `PyMuPDF4LLM`, `Unstructured`) that detect bounding boxes & reading order |
| **Scanned PDFs / Images** | 0 characters extracted! | Run **OCR** (`Tesseract`, `PaddleOCR`, `Docling`) or pass page images to a **Vision LLM** (GPT-4o / Gemini / Claude) to transcribe into Markdown |
| **Charts & Diagrams** | Ignored completely | Use a **Vision LLM** during offline ingestion to generate a factual text description/summary of the chart and index that text |
| **Headers / Footers / Page Numbers** | Repeated `"Confidential - Page 12"` pollutes every chunk | Strip recurring headers/footers and store `page: 12` in **chunk metadata** instead |
| **Codebases** | Fixed-size chunking cuts functions in half | Use AST / language-aware splitters (`tree-sitter`) to chunk by **function/class** |

---

## 3. Popular Parsing Tools Compared

| Tool | Best For | Pros |
| :--- | :--- | :--- |
| **`PyMuPDF` (`fitz` / `pymupdf4llm`)** | Fast digital PDFs → Markdown | Ultra-fast, lightweight, local, free |
| **`Docling` (IBM, Open-Source)** | Complex PDFs with tables, layouts, DOCX, PPTX | Best open-source table & layout preservation right now |
| **`Unstructured`** | Multi-format enterprise ingestion (PDF, HTML, Email, Slack) | Huge format support + structured element types |
| **`LlamaParse` / Vision LLMs** | Very dense financial reports, scanned forms, charts | Highest visual accuracy (costs API tokens per page) |

---

## 4. Quick Self-Check

1. Why should you avoid splitting a financial table across two chunks? *(If the column headers stay in Chunk 1 and row values go to Chunk 2, the LLM loses which number belongs to which column!)*
2. How do you make charts/diagrams inside PDFs searchable in a text RAG pipeline? *(Use a Vision LLM during offline ingestion to generate structured descriptions/summaries and embed those.)*

---

[← Previous: Advanced RAG & Evaluation](../02-rag-from-scratch/04-advanced-rag-and-evaluation.md) | [Home](../README.md) | [Next: Chapter 2 — Production Ops, Sync & Security →](./02-production-ops-sync-security.md)
