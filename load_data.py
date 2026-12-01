from pathlib import Path
import pandas as pd

Data = Path(__file__).parent / "data"

def load_tanzil(path):
    "Read a Tanzil 'sura|aya|text' file into a table."

    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue

        sura, aya, text = line.split("|", 2)    
        rows.append({"sura":int(sura), "aya": int(aya), "text": text})
    return pd.DataFrame(rows)

    
def load_quran():
    arabic = load_tanzil(Data / "quran-simple-clean.txt").rename(columns= {"text": "arabic"})
    english = load_tanzil(Data / "en.sahih.txt").rename(columns= {"text": "english"})
    df = arabic.merge(english, on=["sura", "aya"])
    df["ref"] = df["sura"].astype(str) + ":" + df["aya"].astype(str)
    return df


if __name__ == "__main__":
    df = load_quran()
    print(len(df), "verses")
    print(df.sample(5)[["ref", "english"]])