# Cerita Pendek Terbaik untuk Animasi AI: a short story in Indonesian, written to become an AI animation, for the make.fun competition.
# The story turns on one image: the sunset he paints refuses to dry, and paints him back.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Setiap sore, Pak Darma melukis langit dari atap rumahnya. Suatu senja, langit yang ia lukis tidak mau kering - warna jingga menetes dari kanvas, mengalir ke tangannya, lalu ke dadanya. Di dalam warna itu, ia melihat istrinya yang telah tiada, muda lagi, melambaikan tangan dari jendela rumah pertama mereka. Pak Darma tidak menghapusnya. Ia membiarkan lukisan itu hidup, dan setiap sore sejak itu, langit melukisnya kembali."
LIMIT = 1000


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
