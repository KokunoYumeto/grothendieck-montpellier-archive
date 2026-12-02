# How the run worked: Q93_26_93_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_26_93_088

Page: cote 93, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:02 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=21
2026-12-02 08:23:29 UTC  CROP  P01 P01_c01.jpg scan_box=281,48,538,110 size=700x169
2026-12-02 08:23:30 UTC  CROP  P03 P03_c01.jpg scan_box=537,92,1204,168 size=700x80
2026-12-02 08:23:30 UTC  CROP  P05 P05_c01.jpg scan_box=1070,246,1265,321 size=700x269
2026-12-02 08:23:30 UTC  CROP  P05 P05_c02.jpg scan_box=1255,224,1461,311 size=700x296
2026-12-02 08:23:30 UTC  CROP  P06 P06_c01.jpg scan_box=677,587,1090,701 size=700x193
2026-12-02 08:23:30 UTC  CROP  P07 P07_c01.jpg scan_box=1104,597,1470,666 size=700x132
2026-12-02 08:23:30 UTC  CROP  P08 P08_c01.jpg scan_box=1184,644,1476,703 size=700x141
2026-12-02 08:23:30 UTC  CROP  P09 P09_c01.jpg scan_box=1264,698,1425,748 size=700x217
2026-12-02 08:23:31 UTC  CROP  P10 P10_c01.jpg scan_box=1014,744,1272,849 size=700x285
2026-12-02 08:23:31 UTC  CROP  P10 P10_c02.jpg scan_box=894,806,1152,960 size=700x418
2026-12-02 08:23:31 UTC  CROP  P11 P11_c01.jpg scan_box=701,974,1311,1161 size=700x215
2026-12-02 08:23:31 UTC  CROP  P11 P11_c02.jpg scan_box=707,1119,1326,1201 size=700x93
2026-12-02 08:23:31 UTC  CROP  P12 P12_c01.jpg scan_box=1210,1319,1477,1389 size=700x184
2026-12-02 08:23:31 UTC  CROP  P14 P14_c01.jpg scan_box=970,1373,1435,1451 size=700x117
2026-12-02 08:23:32 UTC  CROP  P15 P15_c01.jpg scan_box=805,1501,1248,1593 size=700x145
2026-12-02 08:23:32 UTC  CROP  P17 P17_c01.jpg scan_box=491,1692,695,1763 size=700x244
2026-12-02 08:23:32 UTC  CROP  P18 P18_c01.jpg scan_box=998,1737,1209,1882 size=700x481
2026-12-02 08:23:32 UTC  CROP  P19 P19_c01.jpg scan_box=1085,1864,1230,1959 size=700x459
2026-12-02 08:23:32 UTC  CROP  P21 P21_c01.jpg scan_box=1080,1999,1277,2094 size=700x338
2026-12-02 08:23:32 UTC  CROP  P24 P24_c01.jpg scan_box=66,1057,343,1400 size=565x700 on=page.jpg
2026-12-02 08:24:41 UTC  CROP  P17 P17_c02.jpg scan_box=674,1690,1190,1768 size=700x106
2026-12-02 08:24:41 UTC  CROP  P19 P19_c02.jpg scan_box=1020,1867,1202,1960 size=700x358
2026-12-02 08:24:41 UTC  CROP  P21 P21_c02.jpg scan_box=1012,1971,1396,2100 size=700x235 on=page.jpg
2026-12-02 08:25:37 UTC  READINGS  places=17 letters=32 seen_sha256=8bc6daab30fd7be58b6ef9d67188fa042e1321228057bfaa2a76289ada619f50
2026-12-02 08:27:07 UTC  CROP  P15 P15_c02.jpg scan_box=969,1539,1038,1580 size=700x416
2026-12-02 08:29:32 UTC  APPLY  places=17 changed=8 page_sha256=0f1e4a0059f1484d72847fb4c2f35c634a9ad784630b03d4454f33e93ba03ce4 answers_sha256=77773ed7ad5040fa2f558fce676610ab0eebe0a0ee58b24cfc3cdaacaaea98c5 unknown_commands=0
2026-12-02 08:29:32 UTC  DONE  all conditions hold
2026-12-02 09:06:40 UTC  DONE  all conditions hold
```
