
from playwright.sync_api import sync_playwright, TimeoutError

print("STEP 1: Starting Playwright...")

with sync_playwright() as p:

    browser = None

    try:
        print("STEP 2: Launching Firefox browser...")
        browser = p.firefox.launch(headless=False)

        print("STEP 3: Creating a new browser page...")
        page = browser.new_page()

        print("STEP 4: Opening Cricbuzz website...")
        page.goto(
            "https://www.cricbuzz.com/cricket-match/live-scores",
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("STEP 5: Cricbuzz website opened successfully!")

        print("STEP 6: Waiting for live score to appear...")

        # Verify this selector using Inspect Element
        score_locator = page.locator(".cb-lv-scrs-col")

        try:
            score_locator.first.wait_for(
                state="visible",
                timeout=20000
            )

            print("STEP 7: Live score element found!")

            scores = score_locator.all_inner_texts()

            if scores:
                print("\nLIVE CRICKET SCORES")
                print("===================")

                for score in scores:
                    if score.strip():
                        print(score.strip())
            else:
                print("No live match currently available.")

        except TimeoutError:
            print("No live score found within 20 seconds.")
            print("There may be no live match currently.")

        print("\nSTEP 8: Taking screenshot...")

        page.screenshot(
            path="score.png",
            full_page=True
        )

        print("Screenshot saved successfully as score.png")

    except Exception as e:
        print(f"ERROR: {e}")

    finally:
        if browser:
            print("\nSTEP 9: Closing Firefox browser...")
            browser.close()

        print("STEP 10: Program execution completed!")
