# 婦產科次專科重點筆記

個人整理，僅供參考；非任何學會或醫院的官方文件。兼顧專科考試複習與臨床速查。

- 網頁版：https://cxrfile39-cell.github.io/OBGYN/notes/ （由 `build.py` 產生在 `docs/notes/index.html`）
- GitHub 直接閱讀：[NOTES.md](NOTES.md)

## 修改方式

1. 內容寫在 `content.py`，每一條格式為 `("文字", "來源代號 來源代號")`；表格用 `T(標題列, 資料列, "來源", 說明)`。
   多句條目逐句標示：來源以 `|` 分組，組數須等於句數（例：`"PMID1 PMID2 | PMID3"`）；整條只有一筆來源時不必重複寫。
2. 來源代號：純數字為 PubMed PMID（書目在 `refs.json`）；`W_` 開頭為網頁（`web_refs.json`）。
3. 執行 `python3 notes/build.py`，會重新產生網頁與 `NOTES.md`。任何一句沒有來源、來源代號不存在或有未使用的來源，程式會停止並指出是哪一條。

`refs.json` 的 `lv` 是撰寫時實際核對到的範圍（目前全部為「摘要」）：只讀到摘要的條目，引用前請自行查閱原文。

醫學內容以英文書寫並沿用原文獻術語。章節代號與網站的次專科分類相同（general、mfm、rei、gynonc、urogyn、migs、endoscopy、fp、menopause、pag、obmed、fpmrs、genetics、hro）。

更新紀錄：2026-12-30 第一批，14 章各收錄核心主題。2026-12-30 第二批：子癲前症預測（sFlt-1/PlGF）、子宮頸環紮、PPROM（ORACLE、PPROMT）、FGR（DIGITAT、TRUFFLE）、VBAC、carbetocin、ICP（PITCHES）、卵巢癌前導化療、HIPEC、bevacizumab、篩檢（UKCTOCS）、外陰癌前哨淋巴結、WHI 長期追蹤、ECHO、抗膽鹼藥與失智、Cochrane 子宮切除途徑與頂端脫垂手術（2023 版）。2026-12-30 第三批：子宮內膜增生復發、GnRH agonist trigger 預防 OHSS、IUI vs IVF、前哨淋巴結（FIRES）、PORTEC-3、隱匿肉瘤與旋切、遠距藥物流產、停經後骨質疏鬆、Turner 症候群 2024 指引、EULAR APS。2026-12-30 第四批：短子宮頸陰道黃體素（IPD）與環紮比較、PFMT 與子宮托、停經後脫垂局部雌激素、瘻管修補後導尿 7 vs 14 天、乳癌病人熱潮紅非荷爾蒙治療、ESHRE PGT-M。2026-12-30 第五批：雙胞胎早產預防、生育力保存（ESHRE 2020）、男性不孕（EAU 2021）、子宮平滑肌肉瘤輔助治療、mirabegron、門診 vs 住院息肉切除（OPT）、兒童陰唇沾黏。2026-12-30 第六批：腺肌症 MUSA 超音波、CDC 2021 STI、滴蟲 7 天 metronidazole、高泌乳素血症、卵巢交界性腫瘤保留生育、妊娠氣喘、產前 anti-D。2026-12-30 第七批：外陰硬化性苔癬維持治療、GBS 篩檢（ACOG 2020）、內膜異位瘤與 IVF、卵巢生殖細胞瘤保留生育、子宮切除泌尿道損傷。2026-12-30 第八批：復發性念珠菌 oteseconazole、CMV valaciclovir、子宮中隔切除 RCT、顆粒細胞瘤、單孔腹腔鏡套管口疝氣、前置胎盤分娩時機。2026-12-30 第九批：CIN2 主動監測、入院 CTG vs 間歇聽診、ERA、DESKTOP III、子宮內沾黏預防、妊娠急性脂肪肝。2026-12-30 第十批：慢性骨盆痛 GaPP2、子宮內膜搔刮 PIP、子宮頸癌前哨淋巴結 SENTICOL I/II、第一孕期胎兒心臟篩檢、22q11.2 cfDNA。2026-12-30 第十一批：ELITE、MHT 與乳癌 IPD、女性睪固酮、CO2 雷射 vs sham、荷爾蒙避孕與乳癌/憂鬱、產後立即置放 IUD、MOMS、IDENTIFY、ALTAR、PTNS、SAVE U、停經後出血內膜厚度、子宮鏡前 misoprostol、LNG-IUS vs 內膜燒灼、機器手臂子宮切除。2026-12-30 第十二批：單劑 HPV 疫苗（KEN SHE）、青少年內膜異位、OPUS、E-CARE、雙胞胎 cfDNA、FMR1 前突變、vasopressin、腸道準備、當日出院、陰道鏡式子宮鏡、自行注射 DMPA、IUI 刺激網絡統合。2026-12-30 第十三批：結紮失敗率（CREST）、青少年 LARC、兒童外陰陰道炎、後壁修補、門診止痛、tranexamic acid。2026-12-30 第十四批：青少年 PCOS（2023 指引）、大便失禁神經調控、pentosan 黃斑病變、子宮鏡肌瘤切除。各章已補到至少 12 條。
