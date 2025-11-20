class SimplificationAgent:
    def simplify(self, text, image_count):

        cleaned = text.replace("\u200b", "").replace("\xa0", " ")

        lines = cleaned.split("\n")
        final = []
        seen = set()

        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.isdigit():
                continue
            if line in seen:
                continue

            seen.add(line)
            final.append(line)

        simplified = "\n".join(final)

        if image_count > 0:
            alt = f"The document contains {image_count} image(s)."
        else:
            alt = "The document contains mostly text."

        return simplified, alt
