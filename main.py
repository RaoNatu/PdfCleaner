# Made with ❤️ by Natu
# Github: https://github.com/RaoNatu

from pathlib import Path
import pymupdf

URL = "https://www.creditsunny.com"
LINK_TEXT = "Free Newspaper @ creditsunny.com"
LINK_FONT_SIZE = 14

INPUT_FOLDER = Path("/home/natu/Projects/PdfCleaner/input/")
OUTPUT_FOLDER = Path("/home/natu/Projects/PdfCleaner/output/")

FOOTPRINTS = [
    "8890050582",
    "@NewsTG8",
    "NewsTG",
    "t.me/NewsTG8",
    "Telegram"
]

INPUT_FOLDER.mkdir(parents=True, exist_ok=True)
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

for file in INPUT_FOLDER.iterdir():

    if file.suffix.lower() != ".pdf":
        continue

    print(f"\nScanning File: {file.name}")

    document = pymupdf.open(file)

    for page_num in range(document.page_count - 1, -1, -1):

        print(f"Scanning Page: {page_num + 1}")

        page = document[page_num]
        page_text = page.get_text()

        found = any(
            footprint in page_text
            for footprint in FOOTPRINTS
        )

        if found:
            print(f"Promotional Page Found! Page: {page_num + 1}")
            document.delete_page(page_num)
            continue

        font = pymupdf.Font("hebo")

        text_length = font.text_length(
            LINK_TEXT,
            fontsize=LINK_FONT_SIZE
        )

        link_x = 20
        link_y = text_length + 20

        page.insert_text(
            (link_x, link_y),
            LINK_TEXT,
            fontsize=LINK_FONT_SIZE,
            fontname="hebo",
            color=(1, 0, 0),
            rotate=90
        )

        page.insert_link({
            "kind": pymupdf.LINK_URI,
            "from": pymupdf.Rect(
                link_x - 3,
                15,
                link_x + LINK_FONT_SIZE + 3,
                link_y + 3
            ),
            "uri": URL
        })

    output_file = OUTPUT_FOLDER / file.name
    document.save(output_file)

    print(f"File Saved: {output_file}")