# Diabēta riska prognozēšana

Šī projekta mērķis ir izveidot mašīnmācīšanās modeli, kas prognozē, vai cilvēkam varētu būt diabēta risks, balstoties uz dažādiem faktoriem, piemēram, vecumu, dzimumu un simptomiem.

Projektā tiek izmantota **Early Stage Diabetes Risk Prediction Dataset** datu kopa no UCI Machine Learning Repository.

Datu apstrādei tiek izmantota `pandas` bibliotēka, bet prognozēšanai – lēmumu koka (`DecisionTreeClassifier`) algoritms no `scikit-learn` bibliotēkas.

Modelis prognozē divas iespējamās vērtības:

- **Positive** – pozitīvs diabēta rezultāts.
- **Negative** – negatīvs diabēta rezultāts.


## Nepieciešamās Python bibliotēkas

- `pandas` – datu nolasīšanai un apstrādei.
- `scikit-learn` – mašīnmācīšanās modeļa izveidei, apmācībai un novērtēšanai.

## Projekta palaišana

1. Atvērt projekta mapi terminālī.
2. Instalēt nepieciešamās bibliotēkas:

   `pip install pandas scikit-learn`

3. Veikt datu tīrīšanu:

   `python 01_tirisana.py`

4. Palaist mašīnmācīšanās modeli:

   `python 02_modelis.py`

5. Pēc modeļa palaišanas terminālī tiks parādīta modeļa precizitāte, salīdzinājums ar Baseline modeli, divas svarīgākās pazīmes un viens nepareizas prognozes piemērs.

