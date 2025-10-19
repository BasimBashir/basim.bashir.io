# Basim Bashir - Resume Portfolio

## 🌐 Live Resume

This resume is deployed on **GitHub Pages** and automatically updates with every commit to the repository. Recruiters and potential employers can always view the most up-to-date version at:

**Live URL:** [https://basimbashir.github.io/basim.bashir.io/](https://basimbashir.github.io/basim.bashir.io/)

---

## 📄 Converting HTML Resume to PDF

To generate a PDF version of the resume with **100% identical styling** and layout, follow the steps below.

### Prerequisites

* **Python 3.8+** installed on your system
* **Git** installed

### Step 1: Clone the Repository

```bash
git clone https://github.com/BasimBashir/basim.bashir.io.git
cd basim.bashir.io
```

### Step 2: Create Python Virtual Environment

Create and activate a virtual environment to isolate dependencies:

**On Linux/macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

Install Playwright and its browser binaries:

```bash
pip install playwright
playwright install chromium
```

> **Note:** The `playwright install chromium` command downloads the Chromium browser binary (~100MB). This is required for PDF generation.

### Step 4: Run the PDF Converter

Execute the conversion script:

```bash
python convert_resume.py
```

### Output

The script will generate two PDF files in the current directory:

* **`resume_light.pdf`** - Light theme version (professional, printer-friendly)
* **`resume_dark.pdf`** - Dark theme version (modern, screen-optimized)

```
✅ PDF generated: resume_light.pdf
   Captured dimensions: 1400px × 5234px
   Theme: light

✅ PDF generated: resume_dark.pdf
   Captured dimensions: 1400px × 5234px
   Theme: dark

🎉 Perfect PDFs created with exact HTML rendering!
```

---

## 🛠️ Technical Details

### How It Works

The PDF converter uses **Playwright** to:

1. Launch a headless Chromium browser
2. Load the HTML resume file
3. Apply the selected theme (light/dark)
4. Disable animations and transitions for consistent rendering
5. Calculate exact page dimensions
6. Generate pixel-perfect PDF with Chrome's printing engine

### Features

✅ **100% Exact HTML rendering** - Zero layout changes

✅ **Perfect color preservation** - All gradients, shadows, and colors intact

✅ **Both themes available** - Light (professional) and Dark (modern)

✅ **No content truncation** - Captures full page height automatically

✅ **Clickable links** - All LinkedIn, GitHub, email links remain functional

✅ **Print background graphics** - Backgrounds and styling fully preserved

---

## 🔄 Updating the Resume

### For Web Version (GitHub Pages)

1. Edit `index.html` with your changes
2. Commit and push to the repository:
   ```bash
   git add .git commit -m "Update resume content"
   git push origin main
   ```
3. GitHub Pages will automatically deploy the updated version within 1-2 minutes

### For PDF Version

After updating `index.html`:

1. Pull the latest changes:
   ```bash
   git pull origin main
   ```
2. Activate virtual environment:
   ```bash
   source venv/bin/activate  # Linux/macOS
   # or
   venv\Scripts\activate     # Windows
   ```
3. Regenerate PDFs:
   ```bash
   python convert_resume.py
   ```

---

## 📦 Project Structure

```
basim.bashir.io/
│
├── index.html              # Main resume HTML file
├── convert_resume.py       # PDF conversion script
├── README.md               # This file
│
├── resume_light.pdf        # Generated light theme PDF
├── resume_dark.pdf         # Generated dark theme PDF
│
└── venv/                   # Python virtual environment (git-ignored)
```

---

## 🐛 Troubleshooting

### Issue: "playwright not found"

**Solution:** Ensure you've activated the virtual environment:

```bash
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### Issue: "Chromium browser not installed"

**Solution:** Install Playwright browsers:

```bash
playwright install chromium
```

### Issue: PDF is truncated or missing content

**Solution:** The script already handles this, but if issues persist:

* Increase wait time in `convert_resume.py` (line with `page.wait_for_timeout`)
* Check that all external resources (fonts, icons) are loading properly

### Issue: Fonts look different in PDF

**Solution:** Ensure Font Awesome CDN is accessible. The script waits for network idle to ensure all resources load.

---

## 📧 Contact

**Basim Bashir**

📧 Email: basim.bashir0968@gmail.com

💼 LinkedIn: [linkedin.com/in/basim-bashir-035403214](https://www.linkedin.com/in/basim-bashir-035403214/)

🐙 GitHub: [github.com/basimbashir](https://github.com/basimbashir)

---

## 📄 License

This project is open source and available for personal and professional use.

---

**Last Updated:** October 2025
