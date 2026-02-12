📄 Automated PDF Resume Updater
Layout-Preserving Editing Engine

This project is a high-fidelity PDF manipulation tool built to update resumes without breaking their original design. Unlike standard PDF editors that simply "write over" existing text, this engine uses a Shift & Stitch logic to move original content down, making space for new entries while preserving every icon, sidebar, and margin.
+3

🚀 The Challenge
Editing a PDF is difficult because it is a fixed-coordinate system—it doesn't "reflow" like a Word document. If you add 10 lines of text, you usually overlap the existing content.

This tool was developed to fulfill the following Assignment Requirements:

Handle Any Layout: Works on single-column, two-column, and design-heavy templates.
+1

Natural Edits: Adds 5+ lines of experience and replaces skills without visual artifacts.

Context Awareness: Automatically detects the candidate's domain (e.g., Biotech vs. HR) to ensure the added text is professionally relevant.

Total Preservation: Maintains original fonts, formatting, alignment, and spacing.
+1

🧠 Core Logic: The "Shift & Stitch" Method
To maintain the structural integrity of complex resumes (like those with tables or sidebars), the script follows this process:

Style Scanning: The script analyzes the original document to identify the font family (Serif vs. Sans-Serif) and size to ensure new text blends in naturally.

Section Detection: It locates the exact coordinates of the "Experience" or "Work History" header.

Raster Snapshotting: To preserve layout elements that are hard to parse (like icons or graphic dividers), the script takes a high-resolution snapshot of everything below the insertion point.

Content Reflow:

The original bottom area is wiped clean.

The new 5+ lines of experience are inserted.

The original content snapshot is "stitched" back at the new calculated Y-coordinate.

Overflow Management: If the content is pushed off the page, the script automatically generates a continuation page to hold the remaining original layout.
+1

🛠️ Tech Stack
Language: Python

PDF Engine: PyMuPDF (fitz) - Chosen for its high-speed coordinate-based manipulation.

Frontend: Streamlit - Provides an interactive web interface for manual overrides and auto-detection.

Styling: Standard Base-14 PDF fonts to ensure cross-platform compatibility without "missing font" errors.

🔮 Future Perspective
While this version demonstrates a successful "Layout-Aware" logic, future iterations could include:

LayoutLM Integration: Using deep learning (like Microsoft's LayoutLM) to automatically identify sections instead of keyword-based searching.

Dynamic Font Injection: Implementing a system to extract and embed the exact .ttf files from the original PDF to match custom designer fonts 100%.

Interactive Draggable Elements: A frontend where users can "drag" the new experience block to their preferred location, with the rest of the layout automatically shifting in real-time.