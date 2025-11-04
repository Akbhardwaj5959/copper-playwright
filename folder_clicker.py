def click_folder(page, folder_selector: str):
    if not folder_selector:
        raise ValueError("Folder selector empty")
    try:
        sel = f'a:has-text("{folder_selector}")'
        page.wait_for_selector(sel, timeout=3000)
        page.click(sel)
        return
    except Exception:
        pass
    raise RuntimeError(f"Failed to open folder: {folder_selector}")
