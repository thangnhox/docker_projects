import asyncio
import argparse
import json
import os
import sys
from playwright.async_api import async_playwright
from urllib.parse import urlparse
from collections import Counter

# Helper function to print logs to stderr so they don't pollute JSON stdout
def log_info(message):
    print(message, file=sys.stderr)

async def analyze_website(url: str, output_mode: str):
    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox'])
        page = await browser.new_page()

        requests = []
        console_messages = []
        third_party_domains = set()

        page.on("request", lambda req: requests.append({
            "url": req.url,
            "method": req.method,
            "type": req.resource_type
        }))

        page.on("request", lambda req: third_party_domains.add(urlparse(req.url).netloc))
        page.on("console", lambda msg: console_messages.append({"type": msg.type, "text": msg.text}))

        log_info(f"Navigating to {url} and waiting for network to settle...")

        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
        except Exception as e:
            log_info(f"Navigation note: {e}")

        await browser.close()

        # --- Structure the JSON Data ---
        base_domain = urlparse(url).netloc
        domain_clean = base_domain.replace("www.", "")

        report = {
            "target_url": url,
            "summary": {
                "total_requests": len(requests),
                "resource_types": dict(Counter([r['type'] for r in requests]))
            },
            "api_calls": [r for r in requests if r['type'] in ('fetch', 'xhr')],
            "external_domains": sorted([d for d in third_party_domains if base_domain not in d]),
            "console_errors": [m for m in console_messages if m['type'] == 'error']
        }

        # --- Output Handling ---
        if output_mode == "stdout":
            # Print pure JSON to standard output
            print(json.dumps(report, indent=4))
        else:
            # Save to file
            output_dir = "/output"
            os.makedirs(output_dir, exist_ok=True)

            file_name = f"{domain_clean}_report.json"
            file_path = os.path.join(output_dir, file_name)

            with open(file_path, "w") as f:
                json.dump(report, f, indent=4)

            log_info(f"\n✅ Analysis complete! Results saved to: {file_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze website behavior.")
    parser.add_argument("url", help="The URL to analyze")
    parser.add_argument(
        "--output", 
        choices=["file", "stdout"], 
        default="file", 
        help="Output destination: 'file' (default) or 'stdout'"
    )

    args = parser.parse_args()

    target_url = args.url
    if not target_url.startswith("http"):
        target_url = "https://" + target_url

    asyncio.run(analyze_website(target_url, args.output))
