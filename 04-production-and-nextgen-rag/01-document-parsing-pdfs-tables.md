# Chapter 1: Reading Messy PDFs, Tables & Charts

About **half of all real-world RAG mistakes happen before search even starts** — because real company files aren't neat plain text. They have multi-column layouts, tables, scanned pages, headers, and charts.

---

## 1. Garbage In, Garbage Out (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Why Basic PDF Copy-Paste Breaks RAG</h3>
      <p>Real business documents are full of <strong>two-column pages, financial tables, scanned forms, and charts</strong>.</p>
      <ul>
        <li><strong>Basic text copy-paste:</strong> Reads straight across columns and mashes tables into unreadable gibberish (<code>"Q4 Rev Dept $4.2M Col2..."</code>). When the AI reads scrambled tables, it gives wrong numbers!</li>
        <li><strong>Smart layout readers:</strong> Tools like <code>Docling</code>, <code>PyMuPDF</code>, or image-reading AIs turn messy PDFs into clean <strong>headings, tidy tables, chart descriptions, and page numbers</strong>.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Always open and read the extracted text yourself <em>before</em> blaming search or the AI!</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/08-messy-document-parsing.jpg" alt="Document Parsing: Why Messy PDFs Break RAG" width="100%" />
    </td>
  </tr>
</table>

---

## 2. How to Handle Each Tricky File Type

| File Type | What Goes Wrong With Basic Tools | Clean Real-World Fix |
| :--- | :--- | :--- |
| **Tables (PDF / Word)** | Rows and columns smash into one messy line | Convert tables into clean Markdown tables (`\| Col1 \| Col2 \|`) and keep each table in **one single chunk** (never cut a table in half!) + add a 1-sentence summary of what the table shows |
| **Two-Column PDFs** | Left-column and right-column lines get jumbled together | Use a layout-aware reader (`Docling`, `PyMuPDF4LLM`, `Unstructured`) that reads one column at a time |
| **Scanned PDFs / Photos** | Extracts zero text at all! | Use text-from-image reading (**OCR** like `Tesseract`, `PaddleOCR`, `Docling`) or an image-capable AI (GPT / Gemini / Claude) to transcribe the page |
| **Charts & Diagrams** | Completely skipped by text tools | Have an image-capable AI write a short factual description of the chart during offline prep, and search that text |
| **Repeated Headers & Footers** | `"Confidential - Page 12"` gets repeated in every paragraph | Strip repeated headers/footers and store `page: 12` as a clean tag (metadata) instead |
| **Source Code** | Cutting every 400 words slices functions in half | Split by whole functions and classes so each piece makes sense on its own |

---

## 3. Popular Document Readers Compared

| Tool | Best For | Why People Like It |
| :--- | :--- | :--- |
| **`PyMuPDF` (`pymupdf4llm`)** | Fast digital PDFs | Very fast, lightweight, runs locally for free |
| **`Docling` (Open-Source)** | Tricky PDFs with tables, Word files, slides | Excellent table and column accuracy |
| **`Unstructured`** | Many file types (PDF, HTML, Email, Slack) | Supports almost every office file format |
| **Image-Capable AIs / `LlamaParse`** | Dense financial reports, scanned forms, charts | Best visual accuracy (costs API credits per page) |

---

## 4. Quick Self-Check

1. Why shouldn't you split a financial table across two chunks? *(If the column names stay in Chunk 1 and the numbers go into Chunk 2, the AI can't tell which number belongs to which column.)*
2. How do you make charts inside a PDF searchable? *(Have an image-capable AI write a factual text summary of the chart offline, then index that summary.)*

---

[← Previous: Improving Accuracy & Checking Quality](../02-rag-from-scratch/04-advanced-rag-and-evaluation.md) | [Home](../README.md) | [Next: Chapter 2 — Keeping Files Fresh, Private & Fast →](./02-production-ops-sync-security.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
