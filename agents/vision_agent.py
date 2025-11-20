import fitz

class VisionAgent:
    def extract(self, pdf_path):
        print(f"[VisionAgent] Reading PDF: {pdf_path}")

        doc = fitz.open(pdf_path)
        text = ""
        images = 0

        for page in doc:
            text += page.get_text()
            images += len(page.get_images(full=True))

        return {
            "raw_text": text,
            "image_count": images
        }
