# How the run worked: N34_13_34_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_13_34_156

Page: cote 34, scan 156. Written by tools/done.py from out/progress.log, 2026-12-01 18:04:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:59:01 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=9
2026-12-01 17:59:32 UTC  CROP  P02 P02_c01.jpg scan_box=488,119,817,240 size=700x257
2026-12-01 17:59:32 UTC  CROP  P06 P06_c01.jpg scan_box=219,532,474,633 size=700x277
2026-12-01 17:59:33 UTC  CROP  P09 P09_c01.jpg scan_box=300,638,717,731 size=700x156
2026-12-01 17:59:33 UTC  CROP  P10 P10_c01.jpg scan_box=1259,615,1519,688 size=700x197
2026-12-01 17:59:33 UTC  CROP  P12 P12_c01.jpg scan_box=1009,684,1118,771 size=700x559
2026-12-01 17:59:34 UTC  CROP  P15 P15_c01.jpg scan_box=1063,999,1178,1072 size=700x444
2026-12-01 17:59:34 UTC  CROP  P17 P17_c01.jpg scan_box=1438,1073,1625,1152 size=700x296
2026-12-01 17:59:57 UTC  CROP  P10 P10_c02.jpg scan_box=745,776,999,842 size=700x182
2026-12-01 17:59:58 UTC  CROP  P17 P17_c02.jpg scan_box=1089,220,1237,285 size=700x307 on=G01
2026-12-01 17:59:58 UTC  CROP  P17 P17_c03.jpg scan_box=1532,1068,1618,1154 size=700x700
2026-12-01 18:00:12 UTC  READINGS  places=7 letters=11 seen_sha256=a434d108fcc3256dc9e823856ee9a33150589e7746861778ea8b3a88c6480143
2026-12-01 18:02:34 UTC  APPLY  places=7 changed=4 page_sha256=e2411345c45a57425c19e4c5bab8523687e9e52fb37572447ad278c147c880b4 answers_sha256=3694b95d1d8a8f90f84a297505498486e3380114c242c8d013345dc40323d41e unknown_commands=0
2026-12-01 18:02:34 UTC  DONE  all conditions hold
2026-12-01 18:04:01 UTC  DONE  all conditions hold
```
