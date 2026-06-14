"""
Metadata Remover - Strip EXIF data from images for privacy.
"""
import os, sys
from PIL import Image

class MetadataRemover:
    def clean(self, input_path: str, output_path: str = None) -> str:
        if not output_path:
            name, ext = os.path.splitext(input_path)
            output_path = f"{name}_clean{ext}"
        img = Image.open(input_path)
        data = list(img.getdata())
        clean = Image.new(img.mode, img.size)
        clean.putdata(data)
        clean.save(output_path, quality=95)
        print(f"Cleaned: {os.path.basename(input_path)}")
        return output_path

    def batch(self, directory: str, output: str = "cleaned"):
        os.makedirs(output, exist_ok=True)
        for f in os.listdir(directory):
            if f.lower().endswith((".jpg",".jpeg",".png")):
                self.clean(os.path.join(directory, f), os.path.join(output, f))

if __name__ == "__main__":
    r = MetadataRemover()
    if len(sys.argv) > 1:
        p = sys.argv[1]
        r.batch(p) if os.path.isdir(p) else r.clean(p)
