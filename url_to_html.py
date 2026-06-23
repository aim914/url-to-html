#!/usr/bin/env python3
import urllib.request
import urllib.error
import urllib.parse
import os
import re

# ANSI Colors
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"

BANNER = f"""{CYAN}{BOLD}╔════════════════════╗
   🌐 𝗨𝗥𝗟 𝗧𝗢 𝗛𝗧𝗠𝗟 FILE
╚════════════════════╝{RESET}

✨ {BOLD}𝗙𝗘𝗔𝗧𝗨𝗥𝗘𝗦:{RESET}
• {BLUE}🌍 Fast URL Fetch{RESET}
• {GREEN}📄 Clean HTML Export{RESET}
• {YELLOW}⚡ Instant Processing{RESET}
• {RED}🔒 Secure Extraction{RESET}
"""

def clean_filename(url):
    parsed = urllib.parse.urlparse(url)
    name = parsed.netloc + parsed.path
    # Replace non-alphanumeric chars with underscore
    name = re.sub(r'[^a-zA-Z0-9]', '_', name)
    name = name.strip('_')
    if not name:
        name = "exported_page"
    return f"{name}.html"

def fetch_url_to_html():
    print(BANNER)
    while True:
        try:
            url = input(f"\n{BOLD}{BLUE}🔗 Enter URL (or 'exit' to quit): {RESET}").strip()
            if not url:
                continue
            if url.lower() in ('exit', 'quit', 'e', 'q'):
                print(f"\n{GREEN}Thank you for using URL to HTML File! Goodbye! 👋{RESET}")
                break
            
            # Auto-prepend http:// if not present
            if not re.match(r'^https?://', url, re.IGNORECASE):
                url = "http://" + url
                print(f"{YELLOW}⚠️ No protocol specified. Defaulting to: {url}{RESET}")

            # Suggest a filename
            default_filename = clean_filename(url)
            filename_input = input(f"{BOLD}{GREEN}📁 Enter output filename (default: {default_filename}): {RESET}").strip()
            filename = filename_input if filename_input else default_filename
            if not filename.endswith('.html'):
                filename += '.html'

            print(f"\n{YELLOW}⏳ Fetching {url}...{RESET}")

            # Set up request with a standard User-Agent to avoid getting blocked by some servers
            req = urllib.request.Request(
                url,
                headers={
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
                }
            )

            with urllib.request.urlopen(req, timeout=15) as response:
                html_data = response.read()

                # Save to file
                with open(filename, 'wb') as f:
                    f.write(html_data)

            print(f"{GREEN}✅ Success! Page fetched and saved to: {BOLD}{filename}{RESET} ({len(html_data)} bytes)")

        except urllib.error.HTTPError as e:
            print(f"{RED}❌ HTTP Error {e.code}: {e.reason}{RESET}")
        except urllib.error.URLError as e:
            print(f"{RED}❌ URL Error: {e.reason}. Please check the URL and your connection.{RESET}")
        except Exception as e:
            print(f"{RED}❌ Unexpected error occurred: {e}{RESET}")

if __name__ == "__main__":
    try:
        fetch_url_to_html()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}Process interrupted by user. Exiting...{RESET}")
