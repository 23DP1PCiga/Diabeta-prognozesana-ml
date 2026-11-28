
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

# Nolasa attīrītos datus.
df = pd.read_csv("tirs.csv")

# Saglabā sākotnējās pazīmes kļūdaino prognožu attēlošanai.
X_original = df.drop(columns="class")

# Pārveido teksta vērtības skaitļos.
categorical = X_original.select_dtypes(include="str").columns
X = pd.get_dummies(X_original, columns=categorical)
y = df["class"]

# Sadala datus apmācības un testa daļā.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Izveido un apmāca lēmumu koka modeli.
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# Aprēķina modeļa precizitāti.
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

# Izveido bāzes modeli, kas vienmēr izvēlas biežāko klasi.
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)
baseline_accuracy = accuracy_score(y_test, baseline_predictions)

print("MODEĻA REZULTĀTI")
print(f"Baseline: {baseline_accuracy:.2%}")
print(f"Decision Tree: {accuracy:.2%}")

# Apvieno vienas sākotnējās pazīmes svarīguma vērtības.
importance = pd.Series(model.feature_importances_, index=X.columns)
original_importance = {}

for column in X_original.columns:
    if column == "Age":
        original_importance[column] = importance[column]
    else:
        original_importance[column] = importance[
            importance.index.str.startswith(column + "_")
        ].sum()

print("\nDivas svarīgākās pazīmes:")
print(pd.Series(original_importance).nlargest(2))

# Atrod pirmo nepareizo prognozi.
errors = X_test.index[predictions != y_test]

if len(errors) > 0:
    index = errors[0]
    print("\nNepareiza prognoze:")
    print("Dati:", X_original.loc[index].to_dict())
    print("Pareizā atbilde:", y_test.loc[index])
    print("Modeļa prognoze:", predictions[list(X_test.index).index(index)])
else:
    print("\nTesta datos kļūdu nav.")
