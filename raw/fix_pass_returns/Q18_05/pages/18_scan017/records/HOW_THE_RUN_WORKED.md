# How the run worked: Q18_05_18_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_05_18_017

Page: cote 18, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:10 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 09:35:52 UTC  CROP  P02 P02_c01.jpg scan_box=1325,65,1422,125 size=700x433
2026-12-02 09:35:52 UTC  CROP  P04 P04_c01.jpg scan_box=443,232,600,279 size=700x210
2026-12-02 09:35:52 UTC  CROP  P12 P12_c01.jpg scan_box=21,47,184,211 size=696x700 on=G01
2026-12-02 09:35:52 UTC  CROP  P06 P06_c01.jpg scan_box=689,423,1120,580 size=700x255
2026-12-02 09:35:52 UTC  CROP  P07 P07_c01.jpg scan_box=530,638,706,716 size=700x310
2026-12-02 09:35:52 UTC  CROP  P08 P08_c01.jpg scan_box=208,1108,326,1196 size=700x522
2026-12-02 09:35:53 UTC  CROP  P09 P09_c01.jpg scan_box=256,1211,429,1314 size=700x417
2026-12-02 09:35:53 UTC  CROP  P09 P09_c02.jpg scan_box=511,1207,658,1326 size=700x567
2026-12-02 09:35:53 UTC  CROP  P09 P09_c03.jpg scan_box=542,1360,701,1478 size=700x519
2026-12-02 09:35:53 UTC  CROP  P09 P09_c04.jpg scan_box=982,1363,1104,1476 size=700x648
2026-12-02 09:35:53 UTC  CROP  P09 P09_c05.jpg scan_box=807,1363,1019,1541 size=700x588
2026-12-02 09:35:53 UTC  CROP  P10 P10_c01.jpg scan_box=1514,1684,1602,1762 size=700x620
2026-12-02 09:35:53 UTC  CROP  P11 P11_c01.jpg scan_box=1250,1773,1444,1853 size=700x289
2026-12-02 09:37:28 UTC  READINGS  places=10 letters=19 seen_sha256=ce39d93e0efbe20500904e0eaed31fb560ac5a2b071133c6b993f563e9e0f1a2
2026-12-02 09:40:31 UTC  CROP  X01 X01_c01.jpg scan_box=615,1712,877,1788 size=700x203 on=G04
2026-12-02 09:42:02 UTC  APPLY  places=10 changed=7 page_sha256=594c56b0a5b1367e2911e6cf51100eda78c862c92090c46231a35c82f3b53679 answers_sha256=33cabfd7ac905bce3e37be9f487ef6e75c391d5748b2ac2917e32bc75bf95190 unknown_commands=0
2026-12-02 09:42:02 UTC  DONE  all conditions hold
2026-12-02 09:59:27 UTC  APPLY  places=10 changed=7 page_sha256=594c56b0a5b1367e2911e6cf51100eda78c862c92090c46231a35c82f3b53679 answers_sha256=e1c3f045c55570a8f9549d4e240bb8ed7a178f3868b4271605ce199cecd313d6 unknown_commands=0
2026-12-02 09:59:27 UTC  DONE  all conditions hold
2026-12-02 10:00:33 UTC  DONE  all conditions hold
```
