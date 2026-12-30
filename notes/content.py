# 婦產科次專科重點筆記：內容來源檔
# 每一條 = ("文字", "來源代號 來源代號")；純數字為 PubMed PMID（書目在 refs.json），W_ 開頭為網頁（web_refs.json）
# 多句條目逐句標示：來源以 | 分組，組數須等於句數；整條只有一筆來源時不必重複寫。
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("general", "一般婦產科 General Obstetrics and Gynecology", "AUB · cervical screening · fibroids · PID · endometriosis", [
 ("Abnormal uterine bleeding (FIGO)", [
  ("FIGO AUB System 2 (PALM-COEIN) classifies causes of AUB in the reproductive years: structural causes are polyp, adenomyosis, leiomyoma and malignancy/hyperplasia (PALM); non-structural causes are coagulopathy, ovulatory dysfunction, endometrial, iatrogenic and not yet classified (COEIN).", "21345435 30198563"),
  ("FIGO AUB System 1 standardises the nomenclature for normal and abnormal bleeding symptoms; both systems were published together in 2011 and revised in 2018.", "30198563"),
 ]),
 ("Uterine fibroids", [
  ("Relugolix combination therapy for fibroid-associated heavy menstrual bleeding (LIBERTY 1 and 2): response in 73% and 71% vs 19% and 15% with placebo, with improvement in blood loss, pain, anaemia and uterine volume but not fibroid volume. Bone mineral density was similar to placebo with combination therapy but decreased with relugolix monotherapy.", "33596357"),
 ]),
 ("Cervical cancer screening and HPV vaccination", [
  T(["Age / situation", "USPSTF 2018 recommendation"], [["21–29 years", "Cytology every 3 years (A)"], ["30–65 years", "Cytology every 3 years, hrHPV alone every 5 years, or cotesting every 5 years (A)"], ["<21 years", "Do not screen (D)"], [">65 years with adequate prior screening, not high risk", "Do not screen (D)"], ["Hysterectomy with cervix removed, no history of high-grade lesion or cancer", "Do not screen (D)"]], "30140884", "USPSTF 2018 cervical cancer screening"),
  ("Swedish registry cohort: quadrivalent HPV vaccination was associated with a lower risk of invasive cervical cancer (fully adjusted incidence rate ratio 0.37), and the reduction was largest when vaccinated before age 17 (IRR 0.12).", "32997908"),
 ]),
 ("Pelvic infection and endometriosis", [
  ("CDC STI Treatment Guidelines 2021 added metronidazole to the recommended regimen for pelvic inflammatory disease and updated treatment of gonorrhoea, chlamydia and trichomoniasis.", "34292926"),
  ("ESHRE endometriosis guideline 2022 (109 recommendations) challenges laparoscopy with histology as the diagnostic gold standard; options for pain are analgesics, medical treatment and surgery, with non-pharmacological approaches also discussed.", "35350465"),
 ]),
 ("Endometrial hyperplasia", [
  ("Non-atypical endometrial hyperplasia (Norwegian RCT of LNG-IUS vs two oral MPA 10 mg regimens for 6 months): after an initial complete response, 41% relapsed histologically within 24 months of stopping therapy, with similar rates in all three arms; relapse depended on menopausal status and estrogen level, so continued surveillance and longer progestogen therapy should be considered.", "26630538"),
 ]),
 ("Adenomyosis and vaginitis", [
  ("Revised MUSA consensus (2022): myometrial cysts, hyperechogenic islands and echogenic subendometrial lines and buds are direct ultrasound features of adenomyosis; globular uterus, asymmetrical myometrial thickening, fan-shaped shadowing, translesional vascularity and irregular or interrupted junctional zone are indirect features. 3D ultrasound is recommended to visualise the junctional zone.", "34587658"),
  ("CDC 2021 STI guideline updates include revised treatment of gonorrhoea, chlamydia and trichomoniasis, metronidazole added to PID regimens, alternative bacterial vaginosis options and Mycoplasma genitalium management.", "34292926"),
  ("Trichomoniasis in women (RCT, 623 women): 7-day metronidazole reduced test-of-cure positivity vs a single dose (11% vs 19%; RR 0.55), regardless of bacterial vaginosis status, and should be the preferred regimen.", "30297322"),
 ]),
 ("Vulvar lichen sclerosus", [
  ("Prospective cohort (507 women): remission induced with potent topical corticosteroid followed by long-term titrated maintenance; among compliant patients no biopsy-proven SCC or VIN developed vs 4.7% of partially compliant patients, and symptom suppression was 93.3% vs 58.0%.", "26070005"),
  ("After symptom control with topical steroid, maintenance with a moisturising cream alone kept symptoms stable in 75% of women who had become symptom free, with no worsening of scarring.", "17603391"),
 ]),
 ("Recurrent vulvovaginal candidiasis", [
  ("Recurrent VVC (≥3 episodes in 12 months), VIOLET trials: after fluconazole induction, oral oteseconazole maintenance reduced recurrence through week 48 to 6.7% and 3.9% vs 42.8% and 39.4% with placebo, with no drug-related serious adverse events.", "38319878"),
  ("Oteseconazole was non-inferior to fluconazole for the acute episode (resolution 93.2% vs 95.8%) and superior to placebo as maintenance through 50 weeks (5.1% vs 42.2% with a recurrence).", "35863457"),
 ]),
 ("CIN2 management", [
  ("Untreated CIN2 under active surveillance (36 studies, 3160 women): at 24 months 50% regressed, 32% persisted and 18% progressed; in women <30 years regression was 60% and progression 11%, so surveillance rather than immediate treatment is justified, especially in young women likely to adhere.", "29487049"),
 ]),
 ("Chronic pelvic pain", [
  ("GaPP2 (306 women with chronic pelvic pain and no obvious pelvic pathology): gabapentin did not lower worst or average pain scores vs placebo at 13–16 weeks and caused more side effects, so alternatives to off-label gabapentin should be considered.", "32979978"),
 ]),
])

chap("mfm", "母胎醫學 Maternal-Fetal Medicine", "Preeclampsia prevention · preterm birth · diabetes in pregnancy", [
 ("Preeclampsia prevention and eclampsia", [
  ("ASPRE: in singleton pregnancies at high risk of preterm preeclampsia (first-trimester screening), aspirin 150 mg/day from 11–14 to 36 weeks reduced preterm preeclampsia from 4.3% to 1.6% (OR 0.38).", "28657417"),
  ("PROGNOSIS: in women with clinically suspected preeclampsia at 24–36+6 weeks, an sFlt-1:PlGF ratio ≤38 ruled out preeclampsia within the next week (NPV 99.3%); a ratio >38 had a PPV of 36.7% for preeclampsia within 4 weeks.", "26735990"),
  ("USPSTF 2021: low-dose aspirin 81 mg/day after 12 weeks of gestation for people at high risk of preeclampsia (B recommendation).", "34581729"),
  ("Magpie: magnesium sulphate halved the risk of eclampsia (58% lower; 0.8% vs 1.9%) and probably reduces maternal death, without substantive short-term harm to mother or baby.", "12057549"),
 ]),
 ("Preterm birth", [
  ("EPPPIC IPD meta-analysis: in singletons with previous spontaneous preterm birth or short cervix, vaginal progesterone reduced birth <34 weeks (RR 0.78); 17-OHPC showed a smaller, non-significant effect (RR 0.83, 0.68–1.01). In twins, vaginal progesterone did not reduce birth <34 weeks (RR 1.01).", "33773630"),
  ("OPPTIMUM (vaginal progesterone 200 mg from 22–24 to 34 weeks in women at risk): no significant reduction in preterm birth or composite neonatal outcome, and no benefit or harm on child outcomes at 2 years.", "26921136"),
  ("ALPS: betamethasone at 34+0 to 36+5 weeks in women at high risk of late preterm delivery reduced the neonatal respiratory composite (11.6% vs 14.4%, RR 0.80). Neonatal hypoglycaemia was more common (24.0% vs 15.0%).", "26842679"),
  ("BEAM: magnesium sulphate before anticipated early preterm delivery did not reduce the combined outcome of moderate/severe cerebral palsy or death, but moderate or severe cerebral palsy among survivors fell from 3.5% to 1.9% (RR 0.55).", "18753646"),
  ("Cerclage for prior spontaneous preterm birth <34 weeks with cervical length <25 mm reduced previable birth and perinatal mortality, but reduced birth <35 weeks only when cervical length was <15 mm.", "19788970"),
  ("ORACLE I (PPROM): erythromycin improved neonatal outcomes and prolonged pregnancy; co-amoxiclav also prolonged pregnancy but increased neonatal necrotising enterocolitis and should not be used routinely.", "11293640"),
 ]),
 ("Diabetes in pregnancy", [
  ("HAPO: maternal glucose levels below those diagnostic of diabetes showed strong, continuous associations with birth weight >90th percentile and cord C-peptide >90th percentile, with no obvious threshold at which risk increased.", "18463375"),
  ("TOBOGM: immediate treatment of gestational diabetes diagnosed before 20 weeks modestly lowered the composite of adverse neonatal outcomes (24.9% vs 30.5%), with no material difference in pregnancy-related hypertension or neonatal lean body mass.", "37144983"),
  ("MiTy (type 2 diabetes, metformin added to insulin): no difference in the neonatal composite; better glycaemic control, less insulin, less weight gain and fewer caesarean births, but more small-for-gestational-age infants (13% vs 7%).", "32946820"),
 ]),
 ("Fetal growth restriction", [
  ("DIGITAT: for suspected growth restriction at term, induction vs expectant monitoring gave no important difference in the composite adverse neonatal outcome (5.3% vs 6.1%) or caesarean rate (14.0% vs 13.7%); induced babies were born about 10 days earlier and 130 g lighter.", "21177352"),
  ("TRUFFLE (early FGR, 26–32 weeks): survival without neuroimpairment at 2 years did not differ significantly between CTG short-term variation and ductus venosus–based timing, but among survivors more were free of neuroimpairment when delivery was timed by late ductus venosus changes (95% vs 85%).", "25747582"),
 ]),
 ("Short cervix: vaginal progesterone and cerclage", [
  ("IPD meta-analysis (5 trials, 974 women, singleton with cervical length ≤25 mm): vaginal progesterone reduced preterm birth <33 weeks (RR 0.62) and also reduced respiratory distress syndrome, composite neonatal morbidity and mortality, and NICU admission, while maternal adverse events, congenital anomalies and neurodevelopmental outcomes at 2 years did not differ.", "29157866"),
  ("Singleton with previous spontaneous preterm birth and a midtrimester short cervix: indirect comparison found vaginal progesterone and cerclage equally effective for preventing preterm birth and improving perinatal outcomes.", "29630885"),
 ]),
 ("Twin pregnancy: preterm birth prevention", [
  ("Meta-analysis (11 studies, 3401 women with twins): vaginal progesterone in unselected twin gestations did not reduce preterm birth <34 weeks (RR 0.99) or improve perinatal outcomes, regardless of chorionicity or dose.", "37196896"),
  ("Twins with a sonographic short cervix (IPD meta-analysis, 303 women): vaginal progesterone reduced preterm birth <33 weeks (31.4% vs 43.1%; RR 0.69) and neonatal death (RR 0.53). The 2023 analysis concluded more evidence is needed before routine recommendation in this subgroup.", "28067007|37196896"),
 ]),
 ("Group B streptococcus", [
  ("ACOG 2020: universal GBS vaginal-rectal culture at 36 0/7–37 6/7 weeks, with intrapartum prophylaxis for all positives unless prelabour caesarean with intact membranes; without prophylaxis 1–2% of newborns of colonised women develop early-onset disease. Prophylaxis ≥4 hours is most effective, but obstetric interventions should not be delayed solely to reach 4 hours.", "31977795"),
 ]),
 ("Congenital cytomegalovirus", [
  ("Primary maternal CMV infection in the first trimester or periconception (RCT): valaciclovir reduced fetal infection on amniocentesis (11% vs 30%; OR 0.29), and the effect was clearest for first-trimester infection (11% vs 48%).", "32919517"),
  ("Revised protocol cohort (178 women): positive amniocentesis fell to 7.9% with valaciclovir, and efficacy improved with earlier treatment.", "37157938"),
 ]),
 ("Fetal heart rate monitoring", [
  ("Cochrane 2017 (4 trials, >13 000 low-risk women): admission CTG vs intermittent auscultation tended to increase caesarean section (RR 1.20, 95% CI 1.00–1.44) and increased continuous monitoring and fetal blood sampling, without a difference in perinatal mortality.", "28125772"),
 ]),
 ("First-trimester fetal heart screening", [
  ("Meta-analysis (63 studies, 328 262 fetuses): in non-high-risk pregnancies first-trimester ultrasound detected 55.80% of major cardiac anomalies with specificity 99.98%, and these early diagnoses made up 63.67% of all antenatally diagnosed major cardiac anomalies.", "34369613"),
 ]),
])

chap("rei", "生殖內分泌與不孕症 Reproductive Endocrinology and Infertility", "PCOS · IVF strategy · PGT-A · pregnancy loss · POI", [
 ("PCOS", [
  ("2023 International PCOS Guideline: refined diagnostic criteria with a simplified algorithm, and AMH accepted as an alternative to ultrasound in adults only; recognises metabolic and cardiovascular risk, sleep apnoea, psychological features and high-risk status in pregnancy.", "37580037"),
  ("Letrozole vs clomiphene in PCOS: higher cumulative live birth (27.5% vs 19.1%, rate ratio 1.44) and ovulation (61.7% vs 48.3% of cycles), with no significant difference in congenital anomalies.", "25006718"),
 ]),
 ("IVF strategy and PGT-A", [
  ("Freeze-all in PCOS: higher live birth after first transfer (49.3% vs 42.0%), less pregnancy loss and OHSS (1.3% vs 7.1%), but more preeclampsia (4.4% vs 1.4%) than fresh transfer.", "27509101"),
  ("Freeze-all in ovulatory women: no difference in live birth (48.7% vs 50.2%), but lower OHSS (0.6% vs 2.0%).", "29320646"),
  ("PGT-A in women with ≥3 good-quality blastocysts: conventional IVF gave a cumulative live-birth rate noninferior to PGT-A (81.8% vs 77.2%), although clinical pregnancy loss was lower with PGT-A (8.7% vs 12.6%).", "34818479"),
  ("STAR: PGT-A did not improve ongoing pregnancy overall, per transfer or per intention to treat; a per-transfer benefit in women aged 35–40 was not significant by intention to treat.", "31551155"),
 ]),
 ("Pregnancy loss and premature ovarian insufficiency", [
  ("PROMISE: first-trimester progesterone did not increase live births in unexplained recurrent miscarriage (65.8% vs 63.3%). PRISM: in women with bleeding in early pregnancy, live birth ≥34 weeks was 75% vs 72% (RR 1.03, P=0.08), not significantly higher.", "26605928 | 31067371"),
  ("ESHRE recurrent pregnancy loss guideline (2022 update): 77 recommendations, most supported by low or very low quality evidence; it explicitly lists investigations and treatments that should not be used.", "36873081"),
  ("ESHRE/ASRM POI guideline 2024: prevalence about 3.5%; a single FSH >25 IU/L is now sufficient for diagnosis, with repeat FSH and/or AMH when the diagnosis is uncertain.", "39660328 39652037"),
 ]),
 ("OHSS prevention and IUI vs IVF", [
  ("Cochrane (GnRH antagonist cycles): a GnRH agonist trigger instead of HCG lowered OHSS in fresh autologous cycles (OR 0.15) but also lowered live birth (OR 0.47) and raised early miscarriage; the pregnancy deficit depended on the type of luteal phase support.", "25358904"),
  ("RCT in unexplained or mild male subfertility: healthy child birth was 52% with IVF-single embryo transfer, 43% with modified natural cycle IVF and 47% with IUI plus ovarian stimulation, with multiple pregnancy rates of 6%, 5% and 7%; IVF strategies were non-inferior to IUI with stimulation.", "25576320"),
 ]),
 ("Fertility preservation and male factor", [
  ("ESHRE 2020 female fertility preservation guideline: 78 recommendations covering organisation of care, information and support, pre-FP assessment, FP interventions and after-treatment care, for patients facing gonadotoxic treatment, genetic POI risk, transgender men and age-related fertility loss.", "33225079"),
  ("EAU 2021: every infertile man should have a comprehensive urological assessment to treat modifiable risk factors; infertile men have higher risks of cardiovascular mortality and cancer and should be screened and counselled accordingly, while evidence for empirical treatments is low quality.", "34511305"),
 ]),
 ("Hyperprolactinaemia and prolactinoma", [
  ("Endocrine Society 2011 and Pituitary Society 2023 consensus: work-up should establish the cause of hyperprolactinaemia, including drug-induced cases, and guidance covers dopamine agonist efficacy, adverse effects and withdrawal, indications for surgery and radiotherapy, and prolactinoma management in pregnancy; treatment resistance is rare.", "21296991 37670148"),
 ]),
 ("Endometrioma and IVF", [
  ("Meta-analysis (33 studies): women with endometrioma had live birth rates similar to women without (OR 0.98) but fewer oocytes and more cycle cancellation; surgery before IVF/ICSI did not improve live birth (OR 0.90).", "26168799"),
  ("Surgery for endometrioma does not enhance IVF outcomes and may reduce ovarian reserve, especially with bilateral endometriomas or repeat surgery.", "38631927"),
 ]),
 ("Septate uterus", [
  ("International RCT (80 women with a septate uterus): hysteroscopic septum resection did not improve live birth vs expectant management (31% vs 35%; RR 0.88), and one uterine perforation occurred.", "33793794"),
 ]),
 ("Endometrial receptivity testing", [
  ("Personalised embryo transfer guided by endometrial receptivity array vs standard frozen transfer (10 studies, one RCT): no difference in clinical pregnancy in unselected patients (RR 1.07), so ERA appears to have limited value pending high-quality RCTs.", "36626103"),
 ]),
 ("Endometrial scratching", [
  ("PIP trial (1364 women before IVF): endometrial scratching gave the same live birth rate as no intervention (26.1% vs 26.1%; adjusted OR 1.00), with no differences in pregnancy, miscarriage or ectopic pregnancy.", "30673547"),
 ]),
 ("IUI stimulation choices", [
  ("Network meta-analysis of IUI for unexplained infertility (26 studies, 5316 women): gonadotrophins gave higher live birth/ongoing pregnancy than clomiphene (RR 1.39), letrozole was similar to clomiphene, and gonadotrophin IUI increased multiple pregnancy vs natural cycle IUI.", "31803930"),
 ]),
])

chap("gynonc", "婦科腫瘤 Gynecologic Oncology", "Ovarian · endometrial · cervical cancer · GTD", [
 ("Ovarian cancer", [
  ("SOLO-1: maintenance olaparib in newly diagnosed advanced ovarian cancer with BRCA1/2 mutation cut the risk of progression or death by 70% (HR 0.30; 3-year PFS 60% vs 27%).", "30345884"),
  ("PRIMA: niraparib maintenance after response to first-line platinum prolonged PFS in HRD tumours (21.9 vs 10.4 months, HR 0.43) and in the overall population (13.8 vs 8.2 months, HR 0.62). Grade ≥3 anaemia (31%) and thrombocytopenia (28.7%) were the most common toxicities.", "31562799"),
  ("LION: in advanced ovarian cancer (FIGO IIB–IV) with macroscopically complete resection and clinically normal nodes, systematic pelvic and para-aortic lymphadenectomy did not improve overall or progression-free survival and increased serious complications.", "30811909"),
  ("Neoadjuvant chemotherapy with interval debulking was noninferior to primary debulking for bulky stage IIIC–IV disease (EORTC 55971 HR for death 0.98; CHORUS 0.87), with fewer postoperative adverse events. Complete resection of all macroscopic disease was the strongest predictor of survival.", "20818904 26002111 | 20818904"),
  ("OVHIPEC (stage III after neoadjuvant chemotherapy): adding HIPEC with cisplatin to interval cytoreductive surgery improved recurrence-free survival (14.2 vs 10.7 months, HR 0.66) and overall survival (45.7 vs 33.9 months, HR 0.67).", "29342393"),
  ("GOG-218: bevacizumab with chemotherapy and continued as maintenance prolonged PFS (14.1 vs 10.3 months, HR 0.717) without an overall survival difference; hypertension requiring treatment was more common.", "22204724"),
  ("UKCTOCS: after 16.3 years, annual multimodal or ultrasound screening did not reduce ovarian and tubal cancer deaths; the stage shift with multimodal screening did not translate into lives saved.", "33991479"),
 ]),
 ("Endometrial cancer", [
  ("TCGA defined four molecular groups of endometrial carcinoma: POLE ultramutated, microsatellite-instability hypermutated, copy-number low and copy-number high.", "23636398"),
  ("FIGO 2023 staging adds histological type, lymphovascular space invasion and molecular subclassification, building on TCGA and the ESGO/ESTRO/ESP classification. Example: stage IC = aggressive histology without myometrial invasion; IIB = non-aggressive histology with substantial LVSI.", "37337978"),
  ("First-line chemotherapy plus PD-1 blockade in advanced/recurrent disease: RUBY (dostarlimab) 24-month PFS in dMMR/MSI-H 61.4% vs 15.7% (HR 0.28). NRG-GY018 (pembrolizumab) 12-month PFS in dMMR 74% vs 38% (HR 0.30), with benefit also in pMMR (HR 0.54).", "36972026 | 36972022"),
  ("Universal Lynch syndrome screening by MMR immunohistochemistry in newly diagnosed endometrial cancer: Lynch syndrome was confirmed in 2% of women who completed the protocol.", "31679916"),
  ("Fertility-sparing treatment of stage IA endometrial cancer: pooled complete response within 12 months 86% with LNG-IUS vs 66% with oral progestin.", "39032722"),
 ]),
 ("Cervical cancer", [
  ("LACC: minimally invasive radical hysterectomy (mostly stage IB1) had lower 4.5-year disease-free survival than open surgery (86.0% vs 96.5%; HR 3.74 for recurrence or cervical cancer death).", "30380365"),
  ("SHAPE: in low-risk cervical cancer (≤2 cm, limited stromal invasion), simple hysterectomy with node assessment was noninferior to radical hysterectomy for 3-year pelvic recurrence (2.52% vs 2.17%) and caused less urinary incontinence and retention.", "38416430"),
  ("INTERLACE: weekly carboplatin/paclitaxel induction for 6 weeks before chemoradiotherapy in locally advanced disease improved 5-year PFS (72% vs 64%, HR 0.65) and OS (80% vs 72%, HR 0.60).", "39419054"),
  ("KEYNOTE-A18: pembrolizumab with chemoradiotherapy in high-risk locally advanced cervical cancer improved 24-month PFS (68% vs 57%, HR 0.70).", "38521086"),
 ]),
 ("Gestational trophoblastic disease", [
  ("FIGO 2021: low-risk GTN (FIGO score <7, stages I–III) is treated with single-agent chemotherapy, with survival approaching 100%; high-risk GTN (score ≥7 or stage IV) needs multiagent chemotherapy.", "34669197"),
  ("Low-risk GTN: first-line methotrexate or actinomycin-D; about 25–30% develop resistance, rising to about 70–80% with WHO scores 5–6.", "33741258"),
 ]),
 ("Vulvar cancer", [
  ("GROINSS-V: in early-stage unifocal vulvar cancer with a negative sentinel node, groin recurrence was 2.3% and 3-year survival 97%; sentinel node dissection alone caused far less wound breakdown, cellulitis, recurrent erysipelas and lymphoedema than inguinofemoral lymphadenectomy.", "18281661"),
 ]),
 ("Endometrial cancer: nodes and adjuvant therapy", [
  ("FIRES: indocyanine green sentinel node mapping succeeded in 86%; sensitivity for node-positive disease was 97.2% and negative predictive value 99.6%, so sentinel node biopsy can replace lymphadenectomy for staging, although it misses about 3% of node-positive cases.", "28159465"),
  ("PORTEC-3 (high-risk endometrial cancer): chemoradiotherapy vs radiotherapy alone did not significantly improve 5-year overall survival (81.8% vs 76.7%) but improved failure-free survival (75.5% vs 68.6%), at the cost of more grade 3 or worse adverse events (60% vs 12%).", "29449189"),
 ]),
 ("Uterine leiomyosarcoma", [
  ("Early-stage uterine leiomyosarcoma: 5-year disease-specific survival is 76% for FIGO stage I and 60% for stage II; adjuvant pelvic radiation did not improve outcomes in a randomised trial, and observation with surveillance is recommended after complete resection of non-morcellated, uterine-confined disease.", "29417238"),
  ("Stage I uterine leiomyosarcoma cohort: adjuvant gemcitabine-docetaxel was not associated with lower recurrence (adjusted HR 1.01) or better overall survival than no chemotherapy.", "28747255"),
 ]),
 ("Borderline ovarian tumours", [
  ("Fertility-sparing surgery for borderline ovarian tumours (35 studies, 2921 patients): unilateral cystectomy and serous histology increased relapse risk, laparoscopy and laparotomy had similar relapse, and pregnancy rates were not affected by procedure, histology or approach.", "32748055"),
 ]),
 ("Malignant ovarian germ cell tumours", [
  ("Fertility-sparing surgery for malignant ovarian germ cell tumours (70 patients, median follow-up 92 months): 5-year overall survival was 95.7% for immature teratoma and 100% for dysgerminoma, bilateral involvement was rare (1.4%), all patients resumed regular menses after adjuvant therapy, and 67.6% of those trying conceived.", "37737565"),
  ("Most patients receiving postoperative chemotherapy were given BEP (bleomycin, etoposide, cisplatin); after fertility-sparing surgery 80% of those desiring pregnancy conceived spontaneously, and all had normal cycles within 1 year of chemotherapy.", "21256579"),
 ]),
 ("Granulosa cell tumour", [
  ("Adult-type granulosa cell tumour accounts for 2–4% of ovarian cancers, is usually diagnosed early with a better prognosis than other ovarian cancers, and about 97% carry a somatic FOXL2 missense mutation; surgery is central at diagnosis and relapse, while adjuvant therapy remains exploratory.", "36119817"),
 ]),
 ("Recurrent ovarian cancer surgery", [
  ("DESKTOP III (platinum-sensitive first relapse, 407 patients): secondary cytoreductive surgery plus chemotherapy prolonged overall survival vs chemotherapy alone (53.7 vs 46.0 months; HR 0.75); complete resection was achieved in 75.5% and gave the best outcome (61.9 months), with no 30-day perioperative mortality.", "34874631"),
 ]),
 ("Sentinel nodes in early cervical cancer", [
  ("SENTICOL I: combined radioisotope and blue dye mapping detected a sentinel node in 97.8%, with sensitivity 92.0% and NPV 98.2%; there were no false negatives when sentinel nodes were found bilaterally, so the technique is fully reliable only with bilateral detection.", "21444878"),
  ("SENTICOL II (RCT, 206 patients, mostly stage IB1): sentinel node biopsy alone vs adding pelvic lymphadenectomy lowered lymphatic morbidity (31.4% vs 51.5%) and neurological symptoms, with similar 3-year recurrence-free survival (92.0% vs 94.4%).", "33773275"),
 ]),
])

chap("urogyn", "泌尿婦科與骨盆重建 Urogynecology and Pelvic Reconstructive Surgery", "Stress and urgency incontinence · POP-Q · mesh counselling", [
 ("Stress urinary incontinence", [
  ("TOMUS: retropubic and transobturator midurethral slings were equivalent for 12-month objective success (80.8% vs 77.7%); retropubic slings caused more voiding dysfunction needing surgery (2.7% vs 0%), transobturator slings more neurological symptoms (9.4% vs 4.0%).", "20479459"),
  ("SISTEr: autologous fascial sling had higher success than Burch colposuspension at 24 months (stress-specific 66% vs 49%) but more UTIs, voiding difficulty and postoperative urge incontinence.", "17517855"),
 ]),
 ("Refractory urgency urinary incontinence", [
  ("ROSETTA: intradetrusor onabotulinumtoxinA 200 U gave a small, statistically significant greater reduction in daily urgency incontinence episodes than sacral neuromodulation (−3.9 vs −3.3) of uncertain clinical importance. UTIs were more frequent (35% vs 11%) and self-catheterisation was needed in 8% at 1 month and 2% at 6 months.", "27701661"),
  ("Strong anticholinergic drugs are associated with dementia in a dose-dependent manner; for bladder antimuscarinics, adjusted OR 1.65 with >1095 total standardised daily doses (nested case–control study).", "31233095"),
 ]),
 ("Prolapse assessment and mesh counselling", [
  ("POP-Q is the objective, site-specific system for describing, quantifying and staging pelvic organ support, approved by ICS, AUGS and SGS.", "8694033"),
  ("Before synthetic mesh for prolapse, counsel about benefits, risks and native tissue alternatives; risks include de novo stress incontinence, visceral injury, dyspareunia, pelvic pain, mesh contraction and exposure requiring reoperation.", "21857223"),
 ]),
 ("Conservative management of prolapse", [
  ("International Urogynecology Consultation 2022: evidence from 11 RCTs supports supervised PFMT as first-line treatment for POP-Q stage I–III prolapse, but adding PFMT before and after prolapse surgery gave no additional benefit in 9 of 10 RCTs.", "35980443"),
  ("Ontario HTA 2021: for prolapse, pessaries improved prolapse distress scores and sexual function vs PFMT-based care at 12 and 24 months (low certainty); reported pessary continuation at 12 months was 60%.", "34055111"),
  ("Cochrane 2023: evidence is insufficient for estrogen therapy alone for prolapse symptoms; topical estrogen with a pessary was associated with fewer adverse vaginal events than a pessary alone.", "37431855"),
 ]),
 ("Beta-3 agonist for overactive bladder", [
  ("Mirabegron (β3-adrenoceptor agonist): phase III 12-week trials showed fewer incontinence episodes and micturitions per 24 h, with 50 mg once daily the main clinical dose; in patients aged ≥65 and ≥75 years it was effective and well tolerated, with dry mouth up to sixfold more frequent with tolterodine.", "24602031 24610862"),
 ]),
 ("Recurrent UTI and neuromodulation", [
  ("ALTAR (RCT, women with recurrent UTI): methenamine hippurate was non-inferior to daily antibiotic prophylaxis over 12 months (0.89 vs 1.38 antibiotic-treated UTIs per person-year), offering a non-antibiotic option.", "35264408"),
  ("SUmiT: percutaneous tibial nerve stimulation vs sham for overactive bladder gave moderate or marked improvement in 54.5% vs 20.9% at 13 weeks, with improvements in frequency, nocturia, urgency and urge incontinence.", "20171677"),
 ]),
 ("Bladder pain syndrome", [
  ("Pentosan polysulfate, the only FDA-approved oral therapy for interstitial cystitis, has a strong dose-dependent association with a progressive pigmentary maculopathy that may worsen even after stopping the drug.", "34000253"),
 ]),
])

chap("migs", "微創婦科手術 Minimally Invasive Gynecologic Surgery", "Route of surgery · vNOTES · opportunistic salpingectomy", [
 ("Route of surgery", [
  ("Malignancy changes the choice of route: in LACC, minimally invasive radical hysterectomy for early cervical cancer had worse disease-free survival than open surgery (4.5-year DFS 86.0% vs 96.5%).", "30380365"),
  ("HALON: vNOTES hysterectomy was noninferior to total laparoscopic hysterectomy for completion without conversion, with more same-day discharge (77% vs 43%) and shorter stay (0.8 vs 1.3 days).", "30325565"),
  ("Cochrane 2023 (63 RCTs): vaginal and laparoscopic hysterectomy allow faster return to normal activities than abdominal hysterectomy (about 11 and 13 days sooner); laparoscopic hysterectomy may carry more urinary tract injuries (OR 2.16), and differences between laparoscopic and vaginal hysterectomy are uncertain.", "37642285"),
 ]),
 ("Opportunistic salpingectomy", [
  ("ACOG Committee Opinion 774: removing the fallopian tubes during surgery for benign disease (e.g. hysterectomy) reduces but does not eliminate ovarian cancer risk. Counselling should cover the role of oophorectomy, because bilateral salpingo-oophorectomy causes surgical menopause.", "30913199"),
 ]),
 ("Tissue extraction and occult sarcoma", [
  ("Occult leiomyosarcoma at fibroid surgery is estimated at about 1 per 1960–8300 procedures; advancing age is a key risk factor, tissue fragmentation is associated with poorer outcomes, and contained morcellation is an evolving alternative.", "27253236"),
 ]),
 ("Urinary tract injury", [
  ("US National Inpatient Sample (501 110 benign hysterectomies): vesicoureteral injury risk is low overall but varies by approach; total laparoscopic hysterectomy may carry a higher ureteral injury risk than total abdominal hysterectomy.", "31743796"),
 ]),
 ("Trocar-site hernia", [
  ("Meta-analysis (23 studies, 2471 patients): single-incision laparoscopic surgery through the umbilicus had higher odds of trocar-site hernia than conventional laparoscopy (OR 2.37), and trial sequential analysis judged the evidence conclusive.", "28726142"),
 ]),
 ("Robotic hysterectomy", [
  ("Meta-analysis of robotic benign hysterectomy: vs open surgery it gave shorter stay, less blood loss and fewer complications (OR 0.42); vs laparoscopy it was mainly comparable, with a shorter hospital stay as the main benefit.", "37856058"),
 ]),
 ("Perioperative measures", [
  ("Myomectomy (11 studies, 1067 patients): prophylactic vasopressin reduced intraoperative blood loss, transfusion and operative time without a significant excess of cardiovascular adverse events.", "36241144"),
  ("Mechanical bowel preparation before gynaecological surgery did not improve surgical field view, bowel handling or outcomes and caused adverse effects, so routine use before benign surgery should be abandoned.", "37150431"),
  ("Routine same-day discharge after laparoscopic hysterectomy for endometrial cancer (696 patients) rose from 3.9% to 69.6% without an increase in readmission or complications.", "25956576"),
 ]),
 ("Tranexamic acid", [
  ("Tranexamic acid (usually 1 g IV intraoperatively) reduces blood loss and transfusion in hysterectomy and myomectomy (meta-analysis mean difference −213.1 mL for myomectomy) and delayed haemorrhage after cervical conisation (RR 0.23).", "31865770"),
 ]),
])

chap("endoscopy", "婦科內視鏡 Gynecologic Endoscopy", "Hysteroscopy indications and safety", [
 ("When hysteroscopy does not help", [
  ("TRUST: hysteroscopic septum resection did not improve live birth in women with septate uterus and subfertility, pregnancy loss or preterm birth (31% vs 35%, RR 0.88), and one uterine perforation occurred.", "33793794"),
  ("inSIGHT: routine hysteroscopy before a first IVF cycle in women with a normal transvaginal ultrasound did not improve live birth (57% vs 54%). TROPHY: in recurrent IVF failure with a normal cavity on ultrasound, live birth was 29% in both groups.", "27132052 | 27132053"),
 ]),
 ("Distension media safety", [
  ("AAGL 2013: distension media absorbed systemically in sufficient amounts can cause life-threatening complications, so the physical properties and risks of each medium must be understood for safe diagnostic and operative hysteroscopy.", "23465255"),
 ]),
 ("Hysteroscopic polypectomy", [
  ("OPT trial (507 women with AUB and polyps): outpatient polypectomy was non-inferior to inpatient polypectomy for treatment success at 6 months (73% vs 80%), but failure to remove the polyp was higher (19% vs 7%) and acceptability lower; all 4 uterine perforations occurred in the inpatient group.", "25801579"),
 ]),
 ("Intrauterine adhesions", [
  ("Systematic review (249 publications): new adhesions follow evacuation for early pregnancy loss in 17%, hysteroscopic myomectomy in 16% and septum resection in 28%; intrauterine gel barriers lowered this risk (RR 0.29–0.45), and recurrence after adhesiolysis was about 35% without adjuvants.", "40914965"),
  ("Network meta-analysis (11 studies, 1596 women): after adhesiolysis, copper IUD with balloon or with cross-linked hyaluronic acid gel ranked best for preventing recurrence, and hyaluronic acid gel ranked highest for pregnancy rate.", "34555319"),
 ]),
 ("Postmenopausal bleeding and procedural aspects", [
  ("IPD meta-analysis of endometrial thickness in postmenopausal bleeding (2896 women, 259 cancers): previous accuracy estimates were probably overstated, and a 3 mm cut-off is advised to exclude endometrial carcinoma.", "20567183"),
  ("Misoprostol before hysteroscopy (8 RCTs, 768 patients): oral and vaginal routes gave similar cervical width; the vaginal route dilated slightly faster and caused less diarrhoea.", "31689673"),
  ("Cochrane 2020 (HMB): compared with endometrial ablation, the LNG-IUS gave uncertain differences in amenorrhoea and similar satisfaction at 12 months, but probably more adverse events and possibly more treatment failure at one year.", "32529637"),
 ]),
 ("Office hysteroscopy technique", [
  ("Vaginoscopic (no speculum or tenaculum) outpatient hysteroscopy was less painful than the traditional technique (SMD −0.44), with no difference in failed procedures.", "20374594"),
 ]),
 ("Analgesia for office procedures", [
  ("Network meta-analysis: lidocaine spray was the most effective analgesic for outpatient endometrial biopsy, and naproxen sodium the most effective for outpatient hysteroscopy with endometrial sampling.", "31056314"),
 ]),
 ("Hysteroscopic myomectomy", [
  ("Submucous fibroids are FIGO types 0, 1 and 2; hysteroscopic myomectomy improves heavy bleeding (reported success 70–99%, declining with follow-up) and fertility, and type 2 myomas >3 cm carry a higher risk of needing more than one procedure.", "29483854"),
 ]),
])

chap("fp", "家庭計畫 Family Planning", "LARC · US MEC · emergency contraception · early pregnancy loss", [
 ("Contraceptive effectiveness and eligibility", [
  ("CHOICE: failure rate 4.55 per 100 participant-years with pills, patch or ring vs 0.27 with LARC (adjusted HR 21.8); users under 21 on short-acting methods had about twice the risk of older users.", "22621627"),
  ("US MEC 2024 replaces the 2016 edition: new recommendations for chronic kidney disease and revisions for breastfeeding, postpartum, post-abortion, obesity, surgery and deep vein thrombosis/pulmonary embolism.", "39106314"),
  ("ECHO (eSwatini, Kenya, South Africa, Zambia): HIV incidence did not differ substantially among DMPA-IM, copper IUD and levonorgestrel implant users (DMPA vs copper IUD HR 1.04), and all methods were safe and highly effective.", "31204114"),
 ]),
 ("Emergency contraception", [
  ("Ulipristal acetate vs levonorgestrel within 72 h: pregnancy 1.8% vs 2.6% (OR 0.68, not significant); between 72 and 120 h all three pregnancies occurred with levonorgestrel. Ulipristal can be used up to 5 days after unprotected intercourse.", "20116841"),
  ("The levonorgestrel 52 mg IUD was noninferior to the copper IUD for emergency contraception (pregnancy 0.3% vs 0%).", "33503342"),
 ]),
 ("Medical management of early pregnancy loss", [
  ("Mifepristone 200 mg pretreatment before misoprostol increased complete expulsion after one misoprostol dose (83.8% vs 67.1%) and reduced uterine aspiration (8.8% vs 23.5%).", "29874535"),
 ]),
 ("Telemedicine medical abortion", [
  ("England national cohort: a telemedicine-hybrid model with no-test assessment and no routine ultrasound shortened waiting time, with treatment success (98.8% vs 98.2%), serious adverse events and ectopic pregnancy (0.2% vs 0.2%) not different from traditional care; 96% were satisfied with telemedicine.", "33605016"),
 ]),
 ("Hormonal contraception: risks and postpartum IUD", [
  ("Danish cohort (1.8 million women): current or recent hormonal contraception was associated with breast cancer RR 1.20, rising from 1.09 with <1 year to 1.38 with >10 years of use.", "29211679"),
  ("Danish cohort (>1 million women): hormonal contraception was associated with first antidepressant use (combined pill RR 1.23, progestogen-only pill 1.34, patch 2.0, ring 1.6, LNG-IUS 1.4), with the highest relative risks in adolescents.", "27680324"),
  ("Cochrane 2015: immediate postplacental IUD insertion carries a higher expulsion risk, but the benefit of effective contraception immediately after delivery may outweigh this; adequately powered trials are needed.", "26115018"),
 ]),
 ("Self-injected DMPA", [
  ("Malawi RCT (731 women): self-administered subcutaneous DMPA raised 12-month continuation to 73% vs 45% with provider administration.", "29526707"),
 ]),
 ("Tubal sterilization failure", [
  ("US CREST: 10-year cumulative pregnancy risk after tubal sterilization was highest with clips (36.5/1000) and lowest with unipolar coagulation and postpartum partial salpingectomy (7.5/1000), and highest in women sterilized young with bipolar coagulation (54.3/1000); failure risk persists for years.", "8623843"),
 ]),
])

chap("menopause", "更年期醫學 Menopause Medicine", "WHI · hormone therapy · non-hormonal VMS treatment · GSM", [
 ("Hormone therapy", [
  T(["WHI arm", "Raised risk (HR)", "Lower risk (HR)"], [["CEE + MPA (5.2 years, stopped for breast cancer)", "CHD 1.29, invasive breast cancer 1.26, stroke 1.41, PE 2.13", "Colorectal cancer 0.63, hip fracture 0.66"], ["CEE alone, hysterectomy (6.8 years)", "Stroke 1.39", "Hip fracture 0.61; breast cancer 0.77 (not significant)"]], "12117397 15082697", "Women's Health Initiative principal results"),
  ("WHI long-term follow-up (>20 years): CEE alone after hysterectomy was associated with lower breast cancer incidence (HR 0.78) and breast cancer mortality (HR 0.60), whereas CEE plus MPA was associated with higher breast cancer incidence without a significant difference in breast cancer mortality.", "32721007"),
  ("NAMS 2022: hormone therapy remains the most effective treatment for vasomotor symptoms and GSM and prevents bone loss and fracture. The benefit–risk ratio is favourable for women younger than 60 or within 10 years of menopause without contraindications, and less favourable when started later because of higher absolute risks of CHD, stroke, VTE and dementia.", "35797481"),
 ]),
 ("Non-hormonal treatment of vasomotor symptoms", [
  ("Neurokinin receptor antagonists: fezolinetant 30 and 45 mg (SKYLIGHT 1) and elinzanetant (OASIS 1 and 2) significantly reduced VMS frequency vs placebo at weeks 4 and 12.", "36924778 39172446"),
  ("NAMS 2023 non-hormone statement: recommended — CBT, clinical hypnosis, SSRIs/SNRIs, gabapentin, fezolinetant (Level I) and oxybutynin; not recommended — paced respiration, supplements and herbal remedies, among others.", "37252752"),
 ]),
 ("Genitourinary syndrome of menopause", [
  ("GSM affects about 27–84% of postmenopausal women and is underdiagnosed. Low-dose vaginal estrogen, vaginal DHEA, systemic estrogen and ospemifene are effective for moderate to severe GSM; no progestogen is indicated with low-dose vaginal estrogen, DHEA or ospemifene, although endometrial safety has not been studied beyond 1 year.", "32852449"),
 ]),
 ("Postmenopausal osteoporosis", [
  ("Endocrine Society 2019: assess future fracture risk with country-specific tools, incorporate patient preferences, combine all drug regimens with nutrition, lifestyle measures and fall prevention, and recognise that multiple pharmacologic therapies reduce fracture rates with acceptable risk-benefit profiles.", "30907953"),
 ]),
 ("Hot flashes after breast cancer", [
  ("CEPO review: SNRIs, SSRIs, clonidine and anticonvulsants reduce hot flashes in breast cancer patients; with tamoxifen, venlafaxine, citalopram, clonidine, gabapentin and pregabalin can be used, while paroxetine and fluoxetine should be avoided because they may reduce tamoxifen efficacy. Sertraline, phytoestrogens, black cohosh and St John's wort are not recommended.", "23435567"),
  ("Head-to-head RCT review: venlafaxine 75 mg daily improved hot flashes, citalopram 10–30 mg gave comparable results, gabapentin 900 mg was better than 300 mg, and acupuncture had efficacy similar to venlafaxine and gabapentin with possibly longer durability.", "27015968"),
 ]),
 ("Timing, breast cancer and other therapies", [
  ("ELITE: oral estradiol slowed carotid intima-media thickness progression in women <6 years past menopause but not in those ≥10 years past menopause, consistent with the timing hypothesis; coronary CT measures did not differ.", "27028912"),
  ("Collaborative Group IPD meta-analysis (108 647 breast cancers): every MHT type except vaginal estrogen increased breast cancer risk, rising with duration and greater for estrogen-progestagen than estrogen-only; excess risk was present even in years 1–4 of current use (RR 1.60 and 1.17).", "31474332"),
  ("Testosterone for women (36 RCTs, 8480 participants): improved sexual desire, arousal, orgasm, pleasure and satisfactory sexual event frequency in postmenopausal women with distressing low desire; non-oral routes are preferred for a neutral lipid profile.", "31353194"),
  ("Fractional CO2 laser vs sham for genitourinary syndrome of menopause (RCT, 85 women): no difference in symptom severity, quality of life, vaginal health index or histology at 12 months.", "34636862"),
 ]),
])

chap("pag", "兒童及青少年婦科 Pediatric and Adolescent Gynecology", "Precocious puberty · adolescent HMB · torsion · Müllerian agenesis", [
 ("Puberty and amenorrhoea", [
  ("Central precocious puberty: activation of the hypothalamic–pituitary–gonadal axis before age 8 in girls (9 in boys); most cases in girls are idiopathic, MKRN3 defects cause familial disease, and GnRH agonists are the standard treatment.", "26852255"),
  ("Müllerian agenesis (MRKH) affects 1 in 4,500–5,000 females and usually presents as primary amenorrhoea with typical growth and pubertal development. Management includes evaluation for associated congenital anomalies and psychosocial counselling.", "29266078"),
 ]),
 ("Adolescent heavy menstrual bleeding", [
  ("Evaluate adolescents with heavy menstrual bleeding for anaemia (including ferritin), endocrine causes of anovulation and a bleeding disorder, coordinating with haematology. First-line treatment of acute bleeding is medical.", "31441825"),
 ]),
 ("Adnexal torsion", [
  ("In adolescents up to 46% of torsions involve an ovary without a mass; most associated lesions are functional cysts or benign teratomas. When torsion is suspected, prompt diagnostic laparoscopy is indicated to preserve ovarian function and fertility.", "31348225"),
 ]),
 ("Turner syndrome", [
  ("Turner syndrome affects about 50 per 100 000 females and involves multiple organs throughout life, needing multidisciplinary care; the 2024 international guideline covers diagnosis and genetics, growth, puberty and estrogen treatment, cardiovascular health, transition, fertility counselling, comorbidity surveillance and neurocognition.", "38748847"),
 ]),
 ("Labial adhesions", [
  ("Prepubertal labial adhesions: topical estrogen gave higher resolution than observation (100% vs 85%) in one cohort, and in an RCT with lateral traction reduced severity more than emollient although complete resolution did not differ significantly (36% vs 19%).", "37179197 30385397"),
  ("Betamethasone cream with petroleum ointment is an alternative: success 89.4% vs 80% with estrogen in a comparative study, with labial enlargement in 10% of estrogen-treated girls.", "25552168"),
 ]),
 ("Adolescent HPV vaccination and endometriosis", [
  ("KEN SHE (2275 Kenyan women aged 15–20): a single dose of bivalent or nonavalent HPV vaccine gave 97.5% and 98.8% efficacy against persistent HPV 16/18 infection at 3 years, with durable protection and no vaccine-related severe adverse events.", "38049621"),
  ("Laparoscopy in adolescents: endometriosis was found in 62% of all girls investigated, 75% with treatment-resistant chronic pelvic pain and 70% with dysmenorrhoea, and about a third of affected girls had moderate-severe disease.", "23727940"),
 ]),
 ("Adolescent contraception and prepubertal vulvovaginitis", [
  ("IUDs, implants and DMPA are highly effective, estrogen-free options for adolescents; when barriers are removed, adolescents increasingly choose IUDs and implants and most continue with satisfaction.", "30466840"),
  ("Vulvitis and vulvovaginitis are the most common gynaecological complaint in prepubertal girls, who are anatomically, physiologically and behaviourally at risk; assessment needs careful, non-traumatising anogenital examination, with microscopy and microbiology guiding therapy.", "12369152"),
 ]),
 ("Adolescent PCOS", [
  ("2023 International Guideline (adolescents): diagnosis requires both irregular cycles defined by years post-menarche and clinical or biochemical hyperandrogenism after excluding mimics; ultrasound or AMH should not be used for diagnosis in adolescence, and girls with only one feature can be labelled 'at risk' with symptomatic treatment and follow-up.", "40069730"),
  ("Irregular cycles in the first year after menarche are normal; thereafter cycles <21 or >45 days (1–3 years post-menarche) or <21 or >35 days (>3 years) are irregular, and pelvic ultrasound is not recommended within 8 years of menarche. Low-dose combined pills are indicated for irregular cycles and hyperandrogenism, metformin may be considered, and depression and metabolic screening are recommended.", "32204714|40069730"),
 ]),
])

chap("obmed", "產科內科學 Obstetric Medicine", "Chronic hypertension · PPCM · thyroid · epilepsy · autoimmune · VTE", [
 ("Hypertension and heart", [
  ("CHAP: treating mild chronic hypertension to <140/90 mm Hg lowered the composite of preeclampsia with severe features, medically indicated birth <35 weeks, abruption or fetal/neonatal death (30.2% vs 37.0%, aRR 0.82) without increasing small-for-gestational-age birth.", "35363951"),
  ("Peripartum cardiomyopathy: bromocriptine added to heart failure therapy was associated with high rates of full LV recovery; 1-week and 8-week courses did not differ significantly (trend favouring 8 weeks).", "28934837"),
 ]),
 ("Thyroid", [
  ("ATA 2017 pregnancy guideline covers interpretation of thyroid function tests in pregnancy, iodine nutrition, autoantibodies, hypothyroidism, thyrotoxicosis, nodules and cancer, postpartum thyroid disease and screening.", "28056690"),
  ("Levothyroxine started at 8–20 weeks for subclinical hypothyroidism or hypothyroxinaemia did not improve child IQ or other outcomes to age 5.", "28249134"),
 ]),
 ("Intrahepatic cholestasis of pregnancy", [
  ("PITCHES: ursodeoxycholic acid did not reduce the composite of perinatal death, preterm delivery or neonatal unit admission (23% vs 27%, aRR 0.85), so routine use for this purpose should be reconsidered.", "31378395"),
 ]),
 ("Epilepsy, rheumatic disease and VTE", [
  ("NEAD: in utero valproate exposure lowered IQ at age 3 (mean 92 vs 101 with lamotrigine, 99 with phenytoin, 98 with carbamazepine), in a dose-dependent manner.", "19369666"),
  ("ACR 2020 reproductive health guideline: use effective contraception and plan pregnancy during disease quiescence on pregnancy-compatible medication, with obstetric collaboration.", "32090480"),
  ("ASH 2018: LMWH preferred over unfractionated heparin for acute VTE; antepartum prophylaxis strongly recommended after unprovoked or hormonally associated VTE, and conditionally not recommended after VTE with a resolved non-hormonal provoking factor.", "30482767"),
 ]),
 ("Antiphospholipid syndrome", [
  ("EULAR 2019: low-dose aspirin is recommended for high-risk aPL profiles in asymptomatic carriers, SLE without prior APS events, and non-pregnant women with obstetric APS only; first unprovoked venous thrombosis needs long-term VKA (INR 2–3), and rivaroxaban should not be used in triple-positive APS. In pregnancy after obstetric APS, low-dose aspirin plus prophylactic heparin is recommended; for recurrent complications, therapeutic heparin, hydroxychloroquine or low-dose prednisolone in the first trimester may be considered.", "31092409"),
 ]),
 ("Asthma in pregnancy", [
  ("Maternal asthma is associated with low birthweight (RR 1.46), SGA (RR 1.22), preterm delivery (RR 1.41) and pre-eclampsia (RR 1.54); with active asthma management the excess preterm risk was no longer significant.", "21749633"),
  ("Asthma severity and exacerbations in pregnancy increase the odds of low birthweight and SGA babies; oral corticosteroid use was associated with low birthweight but not preterm delivery.", "34651419"),
 ]),
 ("Acute fatty liver of pregnancy", [
  ("Meta-analysis of observational studies: caesarean delivery in AFLP was associated with lower maternal mortality (RR 0.56) and perinatal mortality (RR 0.52) than vaginal delivery.", "27387594"),
 ]),
])

chap("fpmrs", "女性骨盆醫學與重建手術 Female Pelvic Medicine and Reconstructive Surgery", "Apical prolapse surgery · mesh · obstetric anal sphincter injury", [
 ("Prolapse surgery", [
  ("OPTIMAL: uterosacral ligament suspension and sacrospinous ligament fixation had similar 2-year surgical success (59.2% vs 60.5%) and serious adverse events (about 16.5%); perioperative pelvic muscle training added no benefit.", "24618964"),
  ("PROSPECT: mesh or biological graft augmentation of primary transvaginal anterior/posterior repair did not improve effectiveness or quality of life at 1 year, and more than 1 in 10 women had a mesh complication.", "28010989"),
  ("Cochrane 2023 (apical prolapse): compared with sacral colpopexy for vault prolapse, vaginal procedures led to more awareness of prolapse (RR 2.31), repeat prolapse surgery (RR 2.33), prolapse on examination (RR 1.87) and stress urinary incontinence (RR 1.86).", "37493538"),
 ]),
 ("Obstetric anal sphincter injury (OASIS)", [
  ("Anal incontinence after OASIS rises with tear grade: mean 22.4% (3a), 24.9% (3b), 26.8% (3c) and 28.6% (fourth degree); 3c (OR 1.79) and fourth-degree tears (OR 2.37) carry significantly higher risk than 3a.", "36379266"),
  ("The degree of sphincter tear measured intrapartum was the most important factor for anal incontinence after primary repair, and better pelvic floor muscle strength was associated with fewer symptoms.", "27613623"),
  ("After primary repair, 45% reported some faecal incontinence and forceps delivery doubled the risk; residual sphincter damage did not correlate directly with incontinence severity.", "30387531"),
 ]),
 ("Genitourinary fistula", [
  ("Simple female genital fistula repair (RCT, 524 women): 7-day bladder catheterisation was non-inferior to 14 days, with repair breakdown in 4% vs 3% and no evidence of more urinary retention or residual incontinence up to 3 months.", "25911172"),
 ]),
 ("Uterine-preserving prolapse surgery", [
  ("SAVE U (5-year follow-up): sacrospinous hysteropexy had fewer apical failures with bothersome bulge or repeat surgery than vaginal hysterectomy with uterosacral ligament suspension (1% vs 7.8%) and higher composite success (87% vs 76%).", "31506252"),
 ]),
 ("Sling at prolapse surgery and sacrocolpopexy durability", [
  ("OPUS (337 women without stress incontinence symptoms having vaginal prolapse repair): a prophylactic midurethral sling reduced urinary incontinence at 12 months (27.3% vs 43.0%; NNT 6.3) but increased bladder perforation, UTI, major bleeding and incomplete emptying.", "22716974"),
  ("E-CARE (7-year follow-up of abdominal sacrocolpopexy): failure rates increased over time in both groups, urethropexy prevented SUI longer, and mesh erosion probability reached 10.5%.", "23677313"),
 ]),
 ("Posterior compartment repair", [
  ("Posterior vaginal wall prolapse: midline fascial plication without levatorplasty is the procedure of choice, the transvaginal approach is superior to transanal repair, levatorplasty raises dyspareunia, and no evidence supports mesh or biological grafts.", "24142058"),
 ]),
 ("Faecal incontinence", [
  ("Sacral nerve stimulation for faecal incontinence: improvements in symptom scores and quality of life persisted at ≥36 months (36 studies, 3770 subjects), but revision rate was 35.2% and explantation 19.7%.", "39152989"),
  ("Percutaneous tibial nerve stimulation had effectiveness comparable to sacral nerve stimulation at 12 months and may be tried before SNS, although longer-term evidence is lacking.", "24037562"),
 ]),
])

chap("genetics", "生殖遺傳學 Reproductive Genetics", "cfDNA · CMA · prenatal exome · carrier screening", [
 ("Aneuploidy screening", [
  ("NEXT (routine-risk population, ~12.5 weeks): cfDNA detected 38/38 trisomy 21 cases vs 78.9% with standard screening, with false-positive rate 0.06% vs 5.4% and PPV 80.9% vs 3.4%.", "25830321"),
  ("ACOG PB 226: every patient should be counselled in each pregnancy about options for chromosomal screening and diagnostic testing; no single test is superior in all circumstances.", "32804883"),
 ]),
 ("Diagnostic testing after an anomaly", [
  ("Prenatal chromosomal microarray found all aneuploidies and unbalanced rearrangements seen on karyotype (but not balanced translocations or triploidy), plus clinically relevant CNVs in 6.0% of fetuses with a structural anomaly and 1.7% of those tested for maternal age or positive screening when karyotype was normal.", "23215555"),
  ("Exome sequencing of fetuses with structural anomalies and normal karyotype/CMA added a diagnostic variant in 8.5% (PAGE) and 10% (Petrovski).", "30712880 30712878"),
 ]),
 ("Carrier screening", [
  ("ACMG 2021: carrier screening moved from ethnicity-based conditions to panethnic screening (cystic fibrosis, then spinal muscular atrophy); next-generation sequencing enables a defined, equitable approach to screening for autosomal recessive and X-linked conditions.", "34285390"),
 ]),
 ("Preimplantation genetic testing for monogenic disease", [
  ("ESHRE PGT Consortium 2020 good practice papers cover the organisation of a PGT centre (patient selection, counselling, follow-up of PGT pregnancies and babies) and technical PGT-M strategies, including special cases such as de novo variants, consanguinity, HLA typing, exclusion testing and mitochondrial DNA disorders.", "32524036 32500103"),
 ]),
 ("22q11.2 deletion screening", [
  ("Prospective cohort (20 887 women): cfDNA screening for 22q11.2 deletion (prevalence 1 in 1524) had sensitivity 75.0%, specificity 99.84% and PPV 23.7%; an updated algorithm detected 83.3% with a lower false-positive rate.", "35033576"),
  ("Targeted cfDNA test in a prospective evaluation: sensitivity 69.6% and specificity 100%, detecting common and smaller nested 22q11.2 deletions.", "34090308"),
 ]),
 ("Fetal surgery and incidental cfDNA findings", [
  ("MOMS trial: prenatal repair of myelomeningocele reduced shunt placement (40% vs 82%) and improved motor outcomes at 30 months vs postnatal repair, but increased preterm delivery and uterine dehiscence at delivery.", "21306277"),
  ("IDENTIFY: among pregnant people with unusual or nonreportable clinical cfDNA results, 48.6% had occult cancer; whole-body MRI detected cancer with 98.0% sensitivity, and gains and losses across ≥3 chromosomes predicted cancer in 95.9%.", "39774314"),
 ]),
 ("cfDNA in twins and fragile X premutation", [
  ("cfDNA in twin pregnancies (pooled data): trisomy 21 detection 98.2% with false-positive rate 0.05%, performance similar to singletons for trisomy 21; trisomy 18 and 13 cases were too few for accurate assessment.", "31165549"),
  ("FMR1 premutation carriers (55–200 CGG repeats): about 20% develop fragile X-associated primary ovarian insufficiency, with diminished ovarian reserve, earlier menopause and risk of an affected offspring.", "27995424"),
 ]),
])

chap("hro", "高危險妊娠 High-Risk Obstetrics", "Postpartum haemorrhage · placenta accreta · twins · breech · induction · stillbirth", [
 ("Postpartum haemorrhage", [
  ("WOMAN: tranexamic acid reduced death due to bleeding in postpartum haemorrhage (1.5% vs 1.9%, RR 0.81), especially when given within 3 h of birth (RR 0.69), without reducing hysterectomy or increasing thromboembolic events.", "28456509"),
  ("E-MOTIVE: a calibrated blood-collection drape for early detection plus a first-response bundle (uterine massage, oxytocics, tranexamic acid, IV fluids, examination, escalation) cut severe PPH, laparotomy for bleeding or death from 4.3% to 1.6% (RR 0.40) after vaginal birth.", "37158447"),
  ("CHAMPION: heat-stable carbetocin was noninferior to oxytocin for blood loss ≥500 ml or additional uterotonics after vaginal birth (14.5% vs 14.4%); noninferiority was not shown for blood loss ≥1000 ml.", "29949473"),
 ]),
 ("Placenta accreta spectrum", [
  ("The most common risk factor is previous caesarean delivery, with risk rising with each additional caesarean; normal ultrasound does not exclude PAS, so clinical risk factors are equally important.", "30461695"),
  ("Plan delivery at a level III–IV centre before labour or bleeding, avoid placental disruption, and perform caesarean hysterectomy with the placenta left in situ, with a multidisciplinary team and massive transfusion capability.", "30461695"),
 ]),
 ("Twins and breech", [
  ("Eurofetus: for severe TTTS before 26 weeks, laser coagulation of anastomoses gave higher survival of at least one twin to 28 days (76% vs 56%) and less cystic PVL than serial amnioreduction.", "15238624"),
  ("To minimise perinatal death, consider delivery of uncomplicated dichorionic twins at 37 weeks and monochorionic twins at 36 weeks.", "27599496"),
  ("Term Breech Trial: planned caesarean reduced perinatal mortality or serious neonatal morbidity (1.6% vs 5.0%, RR 0.33) with similar serious maternal morbidity.", "11052579"),
 ]),
 ("Timing of delivery and stillbirth", [
  ("ARRIVE: induction at 39 weeks in low-risk nulliparous women did not significantly lower the perinatal composite (4.3% vs 5.4%) but lowered caesarean delivery (18.6% vs 22.2%).", "30089070"),
  ("PPROMT (preterm pre-labour rupture of membranes close to term): immediate delivery did not reduce neonatal sepsis (2% vs 3%) but increased respiratory distress and caesarean delivery; without signs of infection or fetal compromise, expectant management with surveillance is recommended.", "26564381"),
  ("Trial of labour after caesarean (MFMU): symptomatic uterine rupture 0.7%, with hypoxic-ischaemic encephalopathy after rupture in 0.46 per 1000 term trials of labour; maternal hysterectomy and death did not differ from elective repeat caesarean. Perinatal risk is higher with trial of labour, although absolute risks are low.", "15598960"),
  ("Stillbirth occurs in about 1 in 160 US deliveries; evaluation should include fetal autopsy, gross and histological examination of placenta, cord and membranes, and genetic evaluation.", "32004519"),
 ]),
 ("Rhesus D prophylaxis", [
  ("Cochrane 2015 (2 trials, >4500 women): routine antenatal anti-D at 28 and 34 weeks did not show a conclusive reduction in alloimmunisation (RR 0.42, 95% CI 0.15–1.17; low-quality evidence), although fewer women had a positive Kleihauer test and fewer may have antibodies in a later pregnancy.", "26334436"),
 ]),
 ("Placenta praevia", [
  ("Uncomplicated placenta praevia (retrospective cohort): composite maternal outcomes were similar for elective caesarean vs expectant management at 36 and 37 weeks; maternal bleeding drove most urgent deliveries, and elective delivery at 36 weeks increased low 5-minute Apgar and hypoglycaemia. The authors suggest delivery at 38+0 to 38+6 weeks, especially without antepartum bleeding.", "36261133"),
 ]),
])
