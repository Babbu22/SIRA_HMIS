from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ---------------------------
    # Navigation Helpers
    # ---------------------------

    def open_url(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")
        self.page.wait_for_load_state("networkidle")

    def wait_for_postback(self):
        """
        Important for ASP.NET WebForms
        Handles full page reload / viewstate refresh
        """
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_load_state("networkidle")

    # ---------------------------
    # Safe Actions
    # ---------------------------
    def safe_type(self, locator, text):
        locator.wait_for(state="visible")
        locator.click()
        locator.type(text, delay=50)

    def safe_click(self, locator):
        locator.wait_for(state="visible", timeout=20000)
        locator.scroll_into_view_if_needed()
        locator.click(timeout=20000)

    def safe_fill(self, locator, value: str):
        locator.wait_for(state="visible", timeout=20000)
        locator.scroll_into_view_if_needed()
        locator.click()
        locator.fill("")
        locator.type(value, delay=80)

    def select_area(self, value):
        self.area.click()

        search_box = self.page.locator(".select2-drop-active input.select2-input")
        search_box.fill(value[:3])  # ensure 3 chars

        self.page.wait_for_timeout(1000)

        self.page.locator(
            ".select2-drop-active li.select2-result-selectable",
            has_text=value
        ).first.click()
        
        
    def wait_until_editable(self, selector: str):
        self.page.wait_for_function(
            f"""() => {{
                const el = document.querySelector('{selector}');
                return el && !el.disabled && !el.readOnly;
            }}""",
            timeout=20000
        )

    # ---------------------------
    # jQuery Date Handler
    # ---------------------------

    def set_jquery_date(self, field_id: str, date_value: str):
        self.page.evaluate(
            """
            (id, value) => {
                var el = document.getElementById(id);
                if (window.$ && $(el).datepicker) {
                    $(el).datepicker("setDate", value);
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                } else {
                    el.value = value;
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            """,
            field_id,
            date_value
        )

    # ---------------------------
    # Common Validations
    # ---------------------------

    def verify_element_visible(self, locator):
        expect(locator).to_be_visible(timeout=30000)

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url