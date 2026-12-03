# How the run worked: Q156x8_18_156-8_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_18_156-8_093

Page: cote 156-8, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 12:50:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:33 UTC  PLACES  places=22 pictures=8 his=0 placed_by_map=24
2026-12-03 12:41:26 UTC  CROP  P01 P01_c01.jpg scan_box=926,124,1039,226 size=700x632
2026-12-03 12:41:26 UTC  CROP  P02 P02_c01.jpg scan_box=707,225,805,276 size=700x364
2026-12-03 12:41:26 UTC  CROP  P05 P05_c01.jpg scan_box=1028,544,1657,675 size=700x146
2026-12-03 12:41:27 UTC  CROP  P05 P05_c02.jpg scan_box=1036,656,1349,747 size=700x204
2026-12-03 12:41:27 UTC  CROP  P06 P06_c01.jpg scan_box=1132,718,1595,876 size=700x239
2026-12-03 12:41:27 UTC  CROP  P07 P07_c01.jpg scan_box=782,867,1158,942 size=700x140
2026-12-03 12:41:27 UTC  CROP  P08 P08_c01.jpg scan_box=455,933,605,1015 size=700x383
2026-12-03 12:41:27 UTC  CROP  P10 P10_c01.jpg scan_box=1329,871,1635,991 size=700x275
2026-12-03 12:41:27 UTC  CROP  P11 P11_c01.jpg scan_box=353,996,453,1053 size=700x399
2026-12-03 12:41:28 UTC  CROP  P12 P12_c01.jpg scan_box=401,1023,574,1095 size=700x291
2026-12-03 12:41:28 UTC  CROP  P14 P14_c01.jpg scan_box=473,1218,864,1285 size=700x120
2026-12-03 12:41:28 UTC  CROP  P15 P15_c01.jpg scan_box=838,1292,1222,1382 size=700x164
2026-12-03 12:41:28 UTC  CROP  P16 P16_c01.jpg scan_box=410,1408,854,1498 size=700x142
2026-12-03 12:41:28 UTC  CROP  P17 P17_c01.jpg scan_box=497,1491,851,1612 size=700x239
2026-12-03 12:41:28 UTC  CROP  P19 P19_c01.jpg scan_box=310,1606,432,1677 size=700x407
2026-12-03 12:41:29 UTC  CROP  P20 P20_c01.jpg scan_box=512,1672,924,1793 size=700x206
2026-12-03 12:41:29 UTC  CROP  P21 P21_c01.jpg scan_box=520,1841,916,1967 size=700x223
2026-12-03 12:41:29 UTC  CROP  P22 P22_c01.jpg scan_box=319,1983,412,2040 size=700x429
2026-12-03 12:41:29 UTC  CROP  P23 P23_c01.jpg scan_box=333,2060,560,2125 size=700x200
2026-12-03 12:41:29 UTC  CROP  P24 P24_c01.jpg scan_box=1236,2025,1420,2093 size=700x259
2026-12-03 12:41:29 UTC  CROP  P25 P25_c01.jpg scan_box=526,2123,1089,2335 size=700x264 on=page.jpg
2026-12-03 12:42:52 UTC  READINGS  places=22 letters=42 seen_sha256=0b453abd50623fbe9ad69384888783b46b65eaf95d2e632146e9f36faaf2bcaa
2026-12-03 12:44:13 UTC  CROP  X01 X01_c01.jpg scan_box=1407,1959,1604,2029 size=700x249 on=G08
2026-12-03 12:44:13 UTC  CROP  P14 P14_c02.jpg scan_box=1168,1196,1405,1260 size=700x189
2026-12-03 12:45:28 UTC  APPLY  places=22 changed=7 page_sha256=981832436db1e52fed0f2c0e10e5e8cccf62959bdd9df0d986463da8c354a8a8 answers_sha256=6901b454614b31bcaefb0e876c70c893f4856c34dd182b50d5fe82557599fe50 unknown_commands=0
2026-12-03 12:45:28 UTC  DONE  all conditions hold
2026-12-03 12:50:52 UTC  APPLY  places=22 changed=7 page_sha256=981832436db1e52fed0f2c0e10e5e8cccf62959bdd9df0d986463da8c354a8a8 answers_sha256=5619a95f5f7d719b91878a2e87fb472bfc9bc4a2a160be336523047ceba8ed4b unknown_commands=0
2026-12-03 12:50:52 UTC  DONE  all conditions hold
```
