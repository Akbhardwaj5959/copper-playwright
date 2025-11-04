import time
# from playwright.sync_api import sync_playwright
from playwright.sync_api import sync_playwright

from config import EMAIL_URL, USERNAME, PASSWORD, FOLDER_SELECTOR, DOWNLOADS_DIR, PROCESSED_FILE, LAST_SEEN_FILE
from storage import load_last_seen, save_last_seen, load_processed, save_processed
from folder_clicker import click_folder
from mail_processor import get_message_ids, click_message_by_id, download_attachments

def main():
    processed = load_processed(PROCESSED_FILE)
    last_seen = load_last_seen(LAST_SEEN_FILE)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        page.goto(EMAIL_URL)

        page.get_by_role("textbox", name="Username").fill(USERNAME)
        page.get_by_role("textbox", name="Password").fill(PASSWORD)
        page.get_by_role("button", name="Login").click()

        time.sleep(2)
        click_folder(page, FOLDER_SELECTOR)
        page.wait_for_selector("tr.message")

        ids = get_message_ids(page)
        if not ids:
            print("No mails found.")
            browser.close()
            return

        # Initial benchmark or next-run logic
        if not last_seen:
            print(f"No benchmark found — processing only newest message {ids[0]}")
            newest = ids[0]
            if click_message_by_id(page, newest):
                download_attachments(page, DOWNLOADS_DIR)
                processed.add(newest)
                save_processed(PROCESSED_FILE, processed)
            save_last_seen(LAST_SEEN_FILE, newest)
        else:
            if last_seen in ids:
                idx = ids.index(last_seen)
                new_mails = ids[0:idx]
            else:
                print("Saved benchmark not found — only newest as benchmark")
                new_mails = [ids[0]]

            if new_mails:
                for mid in reversed(new_mails):
                    print(f"Processing new mail {mid}")
                    if click_message_by_id(page, mid):
                        download_attachments(page, DOWNLOADS_DIR)
                        processed.add(mid)
                        save_processed(PROCESSED_FILE, processed)
                latest_benchmark = ids[0]
                save_last_seen(LAST_SEEN_FILE, latest_benchmark)
            else:
                print("No new mails since last benchmark.")
                save_last_seen(LAST_SEEN_FILE, ids[0])

        browser.close()
        print("Finished one-shot run. Benchmark updated.")

if __name__ == "__main__":
    main()
