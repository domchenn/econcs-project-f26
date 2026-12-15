"""Small vector PDF writer for the simple sensitivity charts.

The SVG and PDF charts use the same labels and rectangles. This keeps the
analysis runnable with Python's standard library.
"""


class VectorPDF:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.commands = []

    def color(self, hex_color):
        return " ".join(f"{int(hex_color[i:i+2], 16)/255:.4f}" for i in (1, 3, 5))

    def rectangle(self, x, y, width, height, color):
        # PDF coordinates start at the bottom left. SVG starts at the top left.
        self.commands.append(f"{self.color(color)} rg {x} {self.height-y-height} {width} {height} re f")

    def text(self, x, y, value, size, anchor="start"):
        value = str(value).encode("ascii", "replace").decode("ascii")
        # Helvetica's average character width approximates the alignment used
        # by SVG for the short numeric labels in these figures.
        width = len(value) * size * .52
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        value = value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        self.commands.append(f"0.09 0.13 0.20 rg BT /F1 {size} Tf {x:.2f} {self.height-y} Td ({value}) Tj ET")

    def save(self, path):
        stream = "\n".join(self.commands).encode("ascii")
        objects = [b"<< /Type /Catalog /Pages 2 0 R >>",
                   b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
                   f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.width} {self.height}] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>".encode(),
                   b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
                   f"<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"\nendstream"]
        output = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for index, obj in enumerate(objects, 1):
            offsets.append(len(output))
            output.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
        xref = len(output)
        output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
        for offset in offsets[1:]:
            output.extend(f"{offset:010d} 00000 n \n".encode())
        output.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
        path.write_bytes(output)
