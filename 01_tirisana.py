
import pandas as pd

# Nolasa sākotnējos datus, nemainot oriģinālo CSV failu.
df = pd.read_csv("dati/diabetes_data_upload.csv")

sakuma_rindas = len(df)

print("DATU TĪRĪŠANA")
print("=" * 40)
print(f"Rindas sākumā: {sakuma_rindas}")

# Noņem liekās atstarpes, jo tās var traucēt vienādu kategoriju salīdzināšanu.
for column in df.select_dtypes(include=["str", "object"]).columns:
    df[column] = df[column].str.strip()

# Pārvērš vecuma kolonnu skaitliskā formātā, jo modelim vecums jāuztver kā skaitlis.
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Saskaita un izmet rindas ar trūkstošām vērtībām, jo modelim nepieciešami pilni dati.
missing = df.isna().any(axis=1)
missing_count = missing.sum()
df = df.loc[~missing].copy()

# Izmet rindas ar nederīgu vecumu, jo vecumam jābūt pozitīvam un cilvēkam ticamās robežās.
invalid_age = ~df["Age"].between(1, 120)
invalid_age_count = invalid_age.sum()
df = df.loc[~invalid_age].copy()

# Pārbauda kategoriju vērtības, jo šajās kolonnās drīkst būt tikai iepriekš noteiktās atbildes.
categorical_columns = [
    "Gender",
    "Polyuria",
    "Polydipsia",
    "sudden weight loss",
    "weakness",
    "Polyphagia",
    "Genital thrush",
    "visual blurring",
    "Itching",
    "Irritability",
    "delayed healing",
    "partial paresis",
    "muscle stiffness",
    "Alopecia",
    "Obesity",
    "class"
]

allowed_values = {
    "Gender": ["Male", "Female"],
    "class": ["Positive", "Negative"]
}

for column in categorical_columns:
    if column not in allowed_values:
        allowed_values[column] = ["Yes", "No"]

invalid_category = pd.Series(False, index=df.index)

for column in categorical_columns:
    invalid_category |= ~df[column].isin(allowed_values[column])

invalid_category_count = invalid_category.sum()
df = df.loc[~invalid_category].copy()

# Noņem pilnībā identiskas rindas, jo atkārtoti ieraksti nevajadzīgi palielina to svaru modelī.
duplicates_count = df.duplicated().sum()
df = df.drop_duplicates().copy()

# Saglabā sakārtotos datus atsevišķā failā, lai oriģinālais CSV paliktu nemainīgs.
df.to_csv("tirs.csv", index=False)

beigu_rindas = len(df)

print("\nIZMETO RINDAS")
print("=" * 40)
print(f"Trūkstošas vērtības: {missing_count}")
print(f"Nederīgs vecums: {invalid_age_count}")
print(f"Nederīgas kategorijas: {invalid_category_count}")
print(f"Dublikāti: {duplicates_count}")

print("\nREZULTĀTS")
print("=" * 40)
print(f"Rindas sākumā: {sakuma_rindas}")
print(f"Rindas beigās: {beigu_rindas}")
print(f"Kopā izmestas: {sakuma_rindas - beigu_rindas}")

print("\nSaglabāts fails: tirs.csv")
print("\nKlases pēc tīrīšanas:")
print(df["class"].value_counts())
