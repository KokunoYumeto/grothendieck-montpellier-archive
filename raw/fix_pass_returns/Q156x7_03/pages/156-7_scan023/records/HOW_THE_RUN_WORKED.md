# How the run worked: Q156x7_03_156-7_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_03_156-7_023

Page: cote 156-7, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:01 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-03 12:02:16 UTC  CROP  P01 P01_c01.jpg scan_box=689,112,861,166 size=700x220
2026-12-03 12:02:16 UTC  CROP  P02 P02_c01.jpg scan_box=440,184,600,269 size=700x372
2026-12-03 12:02:16 UTC  CROP  P03 P03_c01.jpg scan_box=240,619,409,732 size=700x468
2026-12-03 12:02:17 UTC  CROP  P03 P03_c02.jpg scan_box=1031,430,1622,646 size=700x256
2026-12-03 12:02:17 UTC  CROP  P03 P03_c03.jpg scan_box=602,676,1049,850 size=700x272
2026-12-03 12:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=434,1191,740,1364 size=700x396
2026-12-03 12:02:17 UTC  CROP  P04 P04_c02.jpg scan_box=842,1204,1108,1308 size=700x274
2026-12-03 12:02:17 UTC  CROP  P05 P05_c01.jpg scan_box=458,1379,707,1462 size=700x233
2026-12-03 12:02:17 UTC  CROP  P06 P06_c01.jpg scan_box=306,1441,592,1552 size=700x272
2026-12-03 12:02:18 UTC  CROP  P07 P07_c01.jpg scan_box=306,1550,484,1640 size=700x354
2026-12-03 12:02:18 UTC  CROP  P09 P09_c01.jpg scan_box=297,1675,713,1761 size=700x145
2026-12-03 12:02:18 UTC  CROP  P10 P10_c01.jpg scan_box=304,1746,602,1826 size=700x188 on=G04
2026-12-03 12:02:18 UTC  CROP  P11 P11_c01.jpg scan_box=663,1738,732,1798 size=700x609 on=G04
2026-12-03 12:02:18 UTC  CROP  P12 P12_c01.jpg scan_box=447,1954,581,2027 size=700x381 on=G04
2026-12-03 12:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=352,2035,770,2131 size=700x161 on=G04
2026-12-03 12:02:19 UTC  CROP  P14 P14_c01.jpg scan_box=1305,2065,1393,2130 size=700x517 on=G04
2026-12-03 12:02:19 UTC  CROP  P15 P15_c01.jpg scan_box=1419,2062,1658,2130 size=700x199 on=G04
2026-12-03 12:02:19 UTC  CROP  P16 P16_c01.jpg scan_box=1078,2142,1416,2275 size=700x275
2026-12-03 12:02:19 UTC  CROP  P16 P16_c02.jpg scan_box=1399,2137,1646,2276 size=700x394
2026-12-03 12:02:19 UTC  CROP  P17 P17_c01.jpg scan_box=297,2212,723,2338 size=700x207
2026-12-03 12:02:19 UTC  CROP  P18 P18_c01.jpg scan_box=617,2237,794,2334 size=700x384
2026-12-03 12:02:20 UTC  CROP  P19 P19_c01.jpg scan_box=1149,866,1298,994 size=700x601
2026-12-03 12:04:34 UTC  READINGS  places=18 letters=36 seen_sha256=17272d5cecd30e3a6f79844e3d5829e6bf9ce39d3b1275e664c6855c60a9f166
2026-12-03 12:09:30 UTC  APPLY  places=18 changed=8 page_sha256=dc245c929a4347816326ea75b7d1fe2889731f6c168be20ffee0aa6375732beb answers_sha256=8c8b21a5b1bf979b889ca02ac21f8ef34e59053c8837a1362708e37541630695 unknown_commands=0
2026-12-03 12:09:30 UTC  DONE  all conditions hold
```
