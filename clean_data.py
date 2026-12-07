"""Merge raw NHS England monthly A&E provider CSVs into one clean file.
Usage: python clean_data.py data/raw   (folder of monthly CSVs) -> ae_clean_merged.csv
"""
import sys, glob
import pandas as pd

folder = sys.argv[1] if len(sys.argv) > 1 else "data/raw"
frames = []
for f in sorted(glob.glob(f"{folder}/*.csv")):
    d = pd.read_csv(f, encoding="latin1").iloc[:, :22]  # some files carry empty extra columns
    d.columns = [c.strip() for c in d.columns]
    frames.append(d)
df = pd.concat(frames, ignore_index=True)

df = df[df["Period"].astype(str).str.startswith("MSitAE-")].copy()   # drop non-data rows
df = df[df["Org Code"].astype(str).str.upper() != "TOTAL"]           # drop England TOTAL rows
df["month"] = pd.to_datetime(df["Period"].str.replace("MSitAE-", "").str.title(), format="%B-%Y")
for c in df.columns[4:22]:
    df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
for c in ["Org Code", "Parent Org", "Org name"]:
    df[c] = df[c].astype(str).str.strip()
df = df.drop_duplicates(["month", "Org Code"], keep="last")          # same month uploaded twice

att = ["A&E attendances Type 1", "A&E attendances Type 2", "A&E attendances Other A&E Department"]
ov = ["Attendances over 4hrs Type 1", "Attendances over 4hrs Type 2", "Attendances over 4hrs Other Department"]
df["attendances"], df["over4"] = df[att].sum(axis=1), df[ov].sum(axis=1)
df["t1_att"], df["t1_over4"] = df[att[0]], df[ov[0]]
df["adm_t1"] = df["Emergency admissions via A&E - Type 1"]
df["wait12"] = df["Patients who have waited 12+ hrs from DTA to admission"]

df.to_csv("ae_clean_merged.csv", index=False)
print(df.shape, df.month.nunique(), "months,", df["Org Code"].nunique(), "orgs")
