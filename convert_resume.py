from playwright.sync_api import sync_playwright
from pathlib import Path


def html_to_pdf_playwright(html_file_path, output_pdf_path, theme='light'):
    """
    Convert HTML to PDF using Playwright - exact browser rendering.
    Most reliable method for pixel-perfect PDF generation.
    
    Args:
        html_file_path: Path to HTML file
        output_pdf_path: Output PDF path  
        theme: 'light' or 'dark'
    """
    
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=True)
        
        # Create context with wider viewport to match desktop rendering
        context = browser.new_context(
            viewport={'width': 1400, 'height': 900},
            color_scheme='dark' if theme == 'dark' else 'light'
        )
        
        page = context.new_page()
        
        # Get absolute path
        html_path = Path(html_file_path).resolve()
        file_url = f'file:///{html_path.as_posix()}'
        
        # Load page and wait for everything
        page.goto(file_url, wait_until='networkidle')
        
        # Wait for fonts and images
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_load_state('load')
        
        # Apply theme
        if theme == 'dark':
            page.evaluate("document.body.setAttribute('data-theme', 'dark')")
        
        # Hide theme toggle button
        page.evaluate("""
            const toggle = document.querySelector('.theme-toggle');
            if (toggle) toggle.style.display = 'none';
        """)
        
        # Remove animations and transitions that might affect layout
        page.evaluate("""
            const style = document.createElement('style');
            style.textContent = `
                * {
                    animation: none !important;
                    transition: none !important;
                }
                .experience-item, .project, .education-item, .skill-category {
                    opacity: 1 !important;
                    transform: none !important;
                }
            `;
            document.head.appendChild(style);
        """)
        
        # Wait for layout to settle
        page.wait_for_timeout(2000)
        
        # Scroll to bottom to trigger any lazy loading
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(500)
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(500)
        
        # Get accurate full page dimensions after everything is loaded
        dimensions = page.evaluate("""
            () => {
                // Force layout recalculation
                document.body.offsetHeight;
                
                const body = document.body;
                const html = document.documentElement;
                
                const height = Math.max(
                    body.scrollHeight,
                    body.offsetHeight,
                    html.clientHeight,
                    html.scrollHeight,
                    html.offsetHeight
                );
                
                const width = Math.max(
                    body.scrollWidth,
                    body.offsetWidth,
                    html.clientWidth,
                    html.scrollWidth,
                    html.offsetWidth
                );
                
                return { width, height };
            }
        """)
        
        print(f"   Captured dimensions: {dimensions['width']}px × {dimensions['height']}px")
        
        # Generate PDF with exact dimensions
        page.pdf(
            path=output_pdf_path,
            width=f"{dimensions['width']}px",
            height=f"{dimensions['height']}px",
            print_background=True,
            margin={'top': '0px', 'right': '0px', 'bottom': '0px', 'left': '0px'},
            prefer_css_page_size=False,
            scale=1.0
        )
        
        browser.close()
        
        print(f"✅ PDF generated: {output_pdf_path}")
        print(f"   Theme: {theme}")


if __name__ == "__main__":
    html_file = "index.html"
    
    print("Generating Light Theme PDF...")
    html_to_pdf_playwright(html_file, "resume_light.pdf", theme='light')
    
    print("\nGenerating Dark Theme PDF...")
    html_to_pdf_playwright(html_file, "resume_dark.pdf", theme='dark')
    
    print("\n🎉 Perfect PDFs created with exact HTML rendering!")