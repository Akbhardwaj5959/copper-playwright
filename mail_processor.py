def get_message_ids(page):
    ids = []
    rows = page.locator("tr.message")
    for i in range(rows.count()):
        r = rows.nth(i)
        mid = r.get_attribute("data-id") or r.get_attribute("data-message-id") or (r.inner_text().strip()[:300] if r.inner_text() else None)
        if mid:
            ids.append(mid)
    return ids

def click_message_by_id(page, mid: str):
    if not mid:
        return False
    sel = f'tr.message[data-id="{mid}"], tr.message[data-message-id="{mid}"]'
    try:
        page.wait_for_selector(sel, timeout=5000)
        page.click(sel)
        return True
    except Exception:
        try:
            page.locator("tr.message").first.click()
            return True
        except Exception:
            return False

def download_attachments(page, downloads_dir):
    saved = []
    try:
        frame = page.frame(name="messagecontframe")
        frame.get_by_role("link", name="").click()
        with page.expect_download() as dl:
            frame.get_by_role("button", name=" Download").click()
        download = dl.value
        path = downloads_dir / download.suggested_filename
        download.save_as(str(path))
        print(f"Downloaded (iframe): {path}")
        saved.append(str(path))
    except Exception as e:
        print(f"Iframe download attempt failed: {e}")

    if saved:
        print(f"Saved {len(saved)} file(s) to {downloads_dir}")
    else:
        print("No PDF attachments found.")
