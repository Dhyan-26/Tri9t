import fitz


def inspect_pdf(pdf_path):
    doc = fitz.open(pdf_path)

    for page_no, page in enumerate(doc, start=1):
        print(f"\n========== PAGE {page_no} ==========\n")

        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if "lines" not in block:
                continue

            for line in block["lines"]:
                for span in line["spans"]:
                    text = span["text"].strip()

                    if text:
                        print(
                            f"Font Size: {span['size']:.1f} | "
                            f"Font: {span['font']} | "
                            f"Text: {text}"
                        )

    doc.close()


if __name__ == "__main__":
    inspect_pdf("data/ct200_manual.pdf")