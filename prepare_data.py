import argparse
import pandas as pd
from pathlib import Path

def main(args):
    df = pd.read_csv(args.infile)
    # Minimal cleaning: standardize strings and drop NAs
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()
    df = df.dropna()
    Path(Path(args.outfile).parent).mkdir(parents=True, exist_ok=True)
    df.to_csv(args.outfile, index=False)
    print(f"Wrote cleaned data to {args.outfile} (rows={len(df)})")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="infile", required=True)
    ap.add_argument("--out", dest="outfile", required=True)
    args = ap.parse_args()
    main(args)
