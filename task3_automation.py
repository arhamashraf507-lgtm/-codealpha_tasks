import os
import shutil
import re

# ═══════════════════════════════════════════════════════════════
#  CodeAlpha Task 3 — Task Automation with Python
#  Includes all 3 automation options:
#    1. Move .jpg files to a new folder
#    2. Extract emails from a .txt file
#    3. Scrape webpage title
# ═══════════════════════════════════════════════════════════════

# ─── OPTION 1: Move .jpg Files ─────────────────────────────────
def move_jpg_files(source_folder=".", destination_folder="JPG_Images"):
    """Move all .jpg/.jpeg files from source folder to destination folder."""
    print("\n📁 JPG File Mover")
    print("─" * 35)

    # Create destination if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)

    moved = 0
    for filename in os.listdir(source_folder):
        if filename.lower().endswith((".jpg", ".jpeg")):
            src = os.path.join(source_folder, filename)
            dst = os.path.join(destination_folder, filename)
            shutil.move(src, dst)
            print(f"  ✅ Moved: {filename}")
            moved += 1

    if moved == 0:
        print("  ⚠️  No .jpg files found in the folder.")
    else:
        print(f"\n✅ Done! {moved} file(s) moved to '{destination_folder}/'")


# ─── OPTION 2: Extract Emails from .txt File ──────────────────
def extract_emails(input_file="input.txt", output_file="emails_found.txt"):
    """Extract all email addresses from a .txt file and save them."""
    print("\n📧 Email Extractor")
    print("─" * 35)

    if not os.path.exists(input_file):
        # Create a demo input file if it doesn't exist
        demo_text = """
        Hello, please contact john.doe@gmail.com for support.
        You can also reach out to sarah_99@yahoo.com or hr@company.org.
        Invalid entries: notanemail, @broken.com, missing@
        For billing, email billing.dept@shopstore.net or accounts@mysite.co.uk
        """
        with open(input_file, "w") as f:
            f.write(demo_text)
        print(f"  📄 Demo '{input_file}' created for testing.")

    with open(input_file, "r") as f:
        content = f.read()

    # Regex pattern for valid emails
    email_pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, content)

    # Remove duplicates while preserving order
    unique_emails = list(dict.fromkeys(emails))

    if not unique_emails:
        print("  ⚠️  No email addresses found!")
    else:
        with open(output_file, "w") as f:
            f.write(f"Emails found in '{input_file}':\n")
            f.write("─" * 30 + "\n")
            for email in unique_emails:
                f.write(email + "\n")
                print(f"  📧 Found: {email}")

        print(f"\n✅ {len(unique_emails)} email(s) saved to '{output_file}'")


# ─── OPTION 3: Scrape Webpage Title ────────────────────────────
def scrape_webpage_title(url="https://www.codealpha.tech", output_file="webpage_title.txt"):
    """Fetch a webpage and extract its <title> tag content."""
    print("\n🌐 Webpage Title Scraper")
    print("─" * 35)

    try:
        import urllib.request
        import urllib.error

        headers = {"User-Agent": "Mozilla/5.0"}
        req = urllib.request.Request(url, headers=headers)

        with urllib.request.urlopen(req, timeout=10) as response:
            html = response.read().decode("utf-8", errors="ignore")

        # Extract <title> using regex (no external lib needed)
        match = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)

        if match:
            title = match.group(1).strip()
            # Clean up whitespace
            title = re.sub(r"\s+", " ", title)
            print(f"  🌐 URL   : {url}")
            print(f"  📌 Title : {title}")

            with open(output_file, "w", encoding="utf-8") as f:
                f.write(f"URL   : {url}\n")
                f.write(f"Title : {title}\n")

            print(f"\n✅ Title saved to '{output_file}'")
        else:
            print("  ⚠️  Could not find <title> tag in the page.")

    except Exception as e:
        print(f"  ❌ Error: {e}")
        print("  💡 Make sure you have internet access and the URL is correct.")


# ─── Main Menu ─────────────────────────────────────────────────
def main():
    print("╔══════════════════════════════════════╗")
    print("║   🤖 TASK AUTOMATION WITH PYTHON     ║")
    print("╚══════════════════════════════════════╝")
    print("\nChoose an automation task:")
    print("  1. Move .jpg files to a new folder")
    print("  2. Extract email addresses from a .txt file")
    print("  3. Scrape webpage title and save it")
    print("  4. Run ALL tasks")

    choice = input("\nEnter choice (1/2/3/4): ").strip()

    if choice == "1":
        folder = input("Source folder path (press Enter for current dir): ").strip() or "."
        move_jpg_files(source_folder=folder)

    elif choice == "2":
        inp = input("Input .txt file path (press Enter for 'input.txt'): ").strip() or "input.txt"
        extract_emails(input_file=inp)

    elif choice == "3":
        url = input("URL to scrape (press Enter for codealpha.tech): ").strip() or "https://www.codealpha.tech"
        scrape_webpage_title(url=url)

    elif choice == "4":
        move_jpg_files()
        extract_emails()
        scrape_webpage_title()

    else:
        print("⚠️  Invalid choice!")

    print("\n👋 Automation complete!")

if __name__ == "__main__":
    main()
