# Modeļa rezultāti

## 1. Datu kopas apraksts

Projektā izmantota **Early Stage Diabetes Risk Prediction Dataset** datu kopa no UCI Machine Learning Repository.

Datu kopa satur 520 ierakstus un 17 kolonnas. Tajā ir informācija par cilvēku vecumu, dzimumu un dažādiem simptomiem, kas var būt saistīti ar diabētu.

Mērķa kolonna ir `class`, kurai ir divas iespējamās vērtības:
- `Positive` – pozitīvs diabēta rezultāts;
- `Negative` – negatīvs diabēta rezultāts.


**Datu avots:** https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset

## 2. Datu tīrīšana

Sākotnēji datu kopā bija 520 ieraksti.

Pārbaudot datus, tika konstatēts:
- Trūkstošas vērtības: 0.
- Nederīgas vecuma vērtības: 0.
- Nederīgas kategoriju vērtības: 0.
- Pilnībā dublēti ieraksti: 269.

Tika izdzēsti 269 pilnībā identiski ieraksti, jo atkārtoti vienādi ieraksti varētu nepamatoti palielināt to ietekmi uz modeļa apmācību.

Pēc datu tīrīšanas palika **251 ieraksts**.

## 3. Modeļa rezultāti

Datu prognozēšanai tika izmantots Decision Tree (lēmumu koka) algoritms.

Dati tika sadalīti divās daļās:
- 80% – modeļa apmācībai;
- 20% – modeļa pārbaudei.

Modeļa rezultāti:

| Modelis | Precizitāte |
|---|---:|
| Baseline | 68.63% |
| Decision Tree | 80.39% |

Decision Tree modelis sasniedza 80.39% precizitāti, kas ir par 11.76 procentpunktiem vairāk nekā Baseline modelim.

Tas nozīmē, ka lēmumu koks testa datos darbojās labāk nekā vienkārša pieeja, kas vienmēr prognozē biežāko klasi.

Tomēr testa kopa ir neliela, tāpēc šis rezultāts vēl nepierāda, ka modelis tikpat labi darbosies ar citiem cilvēkiem.

## 4. Svarīgākās pazīmes

Divas svarīgākās pazīmes pēc modeļa aprēķiniem:

1. **Polyuria** – bieža urinēšana. Svarīguma vērtība: 0.526.
2. **Polydipsia** – pastiprinātas slāpes. Svarīguma vērtība: 0.183.

Šīs pazīmes ir loģiskas, jo bieža urinēšana un pastiprinātas slāpes var būt saistītas ar diabētu.

Pazīmju svarīgums parāda, cik lielā mērā tās palīdzēja modelim veikt prognozes. Tas nenozīmē, ka šīs pazīmes pašas par sevi izraisa diabētu.

## 5. Nepareizas prognozes piemērs

Testa laikā modelis kļūdījās, prognozējot vienu ierakstu.

Personas dati:
- Vecums: 54 gadi.
- Dzimums: Male.
- Bieža urinēšana: No.
- Pastiprinātas slāpes: No.
- Vairāki citi simptomi: Yes.

Pareizā atbilde: `Positive`.

Modeļa prognoze: `Negative`.

Iespējamais kļūdas iemesls ir tas, ka personai nebija divu pazīmju, kurām modelis piešķīra vislielāko svarīgumu. Tomēr personai bija citi simptomi, kas varēja liecināt par diabētu.

Šis piemērs parāda, ka modelis ne vienmēr spēj pareizi novērtēt katru individuālo gadījumu.

## 6. Modeļa izmantošanas ierobežojumi

Šo modeli nedrīkst izmantot, lai noteiktu cilvēkam medicīnisku diagnozi vai pieņemtu ārstēšanas lēmumus.

Modelis ir apmācīts ar nelielu datu kopu no vienas slimnīcas Bangladešā. Tas var kļūdīties un nav pārbaudīts uz dažādām iedzīvotāju grupām. Diagnozi drīkst noteikt tikai kvalificēts medicīnas speciālists, izmantojot atbilstošas pārbaudes.

## 7. Pašvērtējums

- Man izdevās atrast piemērotu datu kopu, veikt datu tīrīšanu un apmācīt savu pirmo mašīnmācīšanās modeli.
- Grūtības sagādāja kategorisko datu pārveidošana skaitļos un kļūdu novēršana Python kodā.
- Nākamajā reizē es vēlētos izmēģināt vairākus algoritmus un salīdzināt to rezultātus, lai izvēlētos piemērotāko modeli.