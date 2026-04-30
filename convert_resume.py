"""Generate vector PDFs (CV + cover letter) from local HTML using Playwright.

Why this is different from the old script:
- The old version called page.pdf(width=Xpx, height=Ypx) with custom dimensions
  derived from the rendered web view. That produced a single giant unpaginated
  page with text alignment issues because Chrome was rendering for the web
  viewport then squeezing into a non-A4 PDF page.
- This version uses preferCSSPageSize and the @page rules in each HTML, which
  produces properly paginated A4 PDFs with selectable text and correct kerning.
- Elements with [data-screen-only] are hidden during PDF render so the variants
  reference block in cover-letter.html only shows in the browser.
"""

from pathlib import Path
from playwright.sync_api import sync_playwright


# (input_html, output_pdf) pairs
TARGETS = [
    ("index.html", "Basim_Bashir_CV.pdf"),
    ("cover-letter.html", "Basim_Bashir_Cover_Letter.pdf"),
]


def render_pdf(html_file: str, output_pdf: str) -> None:
    html_path = Path(html_file).resolve()
    if not html_path.exists():
        print(f"  Skipping {html_file} — file not found.")
        return

    file_url = f"file:///{html_path.as_posix()}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(color_scheme="light")
        page = context.new_page()

        page.goto(file_url, wait_until="networkidle")
        page.wait_for_load_state("load")

        # Force the print theme regardless of any web theme toggle, and hide
        # screen-only chrome (toolbar, variants reference block) from the PDF.
        page.evaluate(
            """
            document.documentElement.setAttribute('data-print', 'true');
            document.querySelectorAll('[data-screen-only]').forEach(el => {
                el.style.display = 'none';
            });
            """
        )

        # Wait for fonts to fully load before capture.
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(400)

        page.pdf(
            path=output_pdf,
            format="A4",
            prefer_css_page_size=True,
            print_background=True,
        )

        browser.close()
        print(f"  Generated: {output_pdf}")


def main() -> None:
    print("Rendering PDFs ...")
    for html_file, output_pdf in TARGETS:
        render_pdf(html_file, output_pdf)
    print("Done.")


if __name__ == "__main__":
    main()
