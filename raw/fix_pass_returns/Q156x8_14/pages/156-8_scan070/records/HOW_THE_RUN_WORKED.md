# How the run worked: Q156x8_14_156-8_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_14_156-8_070

Page: cote 156-8, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:47:43 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 11:48:51 UTC  CROP  P02 P02_c01.jpg scan_box=797,408,955,494 size=700x381
2026-12-03 11:48:51 UTC  CROP  P02 P02_c02.jpg scan_box=1302,388,1504,475 size=700x301
2026-12-03 11:48:51 UTC  CROP  P03 P03_c01.jpg scan_box=365,544,648,673 size=700x319
2026-12-03 11:48:51 UTC  CROP  P05 P05_c01.jpg scan_box=1039,669,1203,750 size=700x346
2026-12-03 11:48:51 UTC  CROP  P07 P07_c01.jpg scan_box=743,998,831,1095 size=635x700
2026-12-03 11:48:52 UTC  CROP  P09 P09_c01.jpg scan_box=861,1133,1080,1200 size=700x214
2026-12-03 11:48:52 UTC  CROP  P10 P10_c01.jpg scan_box=1217,1093,1304,1182 size=684x700
2026-12-03 11:48:52 UTC  CROP  P11 P11_c01.jpg scan_box=1395,1075,1622,1183 size=700x333 on=page.jpg
2026-12-03 11:48:52 UTC  CROP  P13 P13_c01.jpg scan_box=866,1220,987,1298 size=700x451
2026-12-03 11:48:52 UTC  CROP  P15 P15_c01.jpg scan_box=463,1364,548,1455 size=654x700
2026-12-03 11:48:52 UTC  CROP  P16 P16_c01.jpg scan_box=734,1330,895,1430 size=700x435
2026-12-03 11:48:53 UTC  CROP  P17 P17_c01.jpg scan_box=1020,1321,1422,1427 size=700x185
2026-12-03 11:48:53 UTC  CROP  P19 P19_c01.jpg scan_box=1420,1478,1544,1583 size=700x593
2026-12-03 11:48:53 UTC  CROP  P20 P20_c01.jpg scan_box=1219,1636,1347,1735 size=700x541
2026-12-03 11:48:53 UTC  CROP  P21 P21_c01.jpg scan_box=847,1765,991,1829 size=700x311
2026-12-03 11:48:53 UTC  CROP  P22 P22_c01.jpg scan_box=1012,1847,1240,1957 size=700x338
2026-12-03 11:48:53 UTC  CROP  P23 P23_c01.jpg scan_box=717,2027,888,2113 size=700x352
2026-12-03 11:48:53 UTC  CROP  P25 P25_c01.jpg scan_box=775,2109,903,2198 size=700x487
2026-12-03 11:48:54 UTC  CROP  P26 P26_c01.jpg scan_box=15,1581,331,1916 size=660x700 on=page.jpg
2026-12-03 11:49:48 UTC  READINGS  places=21 letters=40 seen_sha256=d7dea07d6304246ad1c45c271d92193e3886328605497579eeb131b97aaf0099
2026-12-03 11:50:37 UTC  CROP  P22 P22_c02.jpg scan_box=746,1961,1011,2024 size=700x166
2026-12-03 11:50:37 UTC  CROP  P20 P20_c02.jpg scan_box=622,1671,910,1769 size=700x238
2026-12-03 11:52:53 UTC  APPLY  places=21 changed=10 page_sha256=06b800463ac9edf35c947ac670b246694ce9551131a7408862742370193f83d1 answers_sha256=e7f2544cc04bf77a314f7da8b55222d638b9b2a7f309141b83689f391fd00589 unknown_commands=0
2026-12-03 11:52:53 UTC  DONE  all conditions hold
```
