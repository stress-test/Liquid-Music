"""Check the files in Luma's shipped ZIP. CI installs skia-python for this step."""
from pathlib import Path
from zipfile import ZipFile

import skia

import module


def main():
    name = module.validate(module.source_files(module.MODULES["luma"][0]), "luma")
    images = shaders = 0
    with ZipFile(module.ROOT / "dist" / name) as archive:
        for entry in archive.namelist():
            ext = Path(entry).suffix
            if ext in {".webp", ".png"}:
                image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(archive.read(entry)))
                if image is None or image.makeRasterImage() is None:
                    raise ValueError(f"Failed to decode {entry}")
                images += 1
            elif ext == ".agsl":
                print(f"Compiling {entry}")
                skia.RuntimeEffect.MakeForShader(archive.read(entry).decode("utf-8"))
                shaders += 1
    if not images or not shaders:
        raise ValueError("Missing Luma artwork")
    print(f"Decoded {images} images, compiled {shaders} shaders.")


if __name__ == "__main__":
    main()
