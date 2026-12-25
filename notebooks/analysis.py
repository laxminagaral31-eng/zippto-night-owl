import pandas as pd

b = "raw_data/1797833337810-zippto_night_owl_v1.1/"
df = pd.read_csv(b + "orders.csv")
print("Rows:", len(df))

# Cleaning
df = df.drop_duplicates()
df = df[df.is_test.astype(str).str.lower() != "true"]

m = {"blr": "Bengaluru", "bangalore": "Bengaluru", "bombay": "Mumbai",
     "gurgaon": "Gurugram", "hyd": "Hyderabad"}
df["city2"] = df.city.str.strip().str.lower().replace(m).str.title()

z = df.created_at.astype(str).str.contains("Z")
df["ist"] = pd.to_datetime(df.created_at.str.replace("Z", ""), format="mixed")
df.loc[z, "ist"] = df.loc[z, "ist"] + pd.Timedelta(hours=5, minutes=30)

d = df[(df.ist >= "2026-09-28") & (df.status == "DELIVERED")].copy()
d["night"] = d.ist.dt.hour < 4

print("Night share %:", round(d.night.mean() * 100, 2))
print(d.groupby("night").gmv.mean())
print(d.groupby("city2").gmv.sum())
