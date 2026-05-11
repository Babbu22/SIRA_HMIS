def wait_for_visible(page, locator):
    page.locator(locator).wait_for(state="visible")
