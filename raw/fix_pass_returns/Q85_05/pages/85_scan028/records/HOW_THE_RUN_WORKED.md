# How the run worked: Q85_05_85_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_05_85_028

Page: cote 85, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:25 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=25
2026-12-02 12:03:27 UTC  CROP  P01 P01_c01.jpg scan_box=712,44,958,119 size=700x213
2026-12-02 12:03:27 UTC  CROP  P02 P02_c01.jpg scan_box=245,125,721,217 size=700x135
2026-12-02 12:03:27 UTC  CROP  P03 P03_c01.jpg scan_box=1446,146,1567,240 size=700x544
2026-12-02 12:03:27 UTC  CROP  P04 P04_c01.jpg scan_box=573,273,1075,435 size=700x226
2026-12-02 12:03:28 UTC  CROP  P07 P07_c01.jpg scan_box=674,757,1120,839 size=700x129
2026-12-02 12:03:28 UTC  CROP  P07 P07_c02.jpg scan_box=899,815,1072,923 size=700x437
2026-12-02 12:03:28 UTC  CROP  P09 P09_c01.jpg scan_box=264,869,447,924 size=700x210
2026-12-02 12:03:28 UTC  CROP  P11 P11_c01.jpg scan_box=656,991,1081,1137 size=700x240
2026-12-02 12:03:29 UTC  CROP  P11 P11_c02.jpg scan_box=1078,1002,1423,1162 size=700x325
2026-12-02 12:03:29 UTC  CROP  P12 P12_c01.jpg scan_box=590,1189,1007,1327 size=700x232
2026-12-02 12:03:29 UTC  CROP  P13 P13_c01.jpg scan_box=1160,1326,1413,1404 size=700x216
2026-12-02 12:03:29 UTC  CROP  P14 P14_c01.jpg scan_box=591,1346,1195,1445 size=700x115
2026-12-02 12:03:30 UTC  CROP  P16 P16_c01.jpg scan_box=647,1464,1013,1522 size=700x111
2026-12-02 12:03:30 UTC  CROP  P17 P17_c01.jpg scan_box=370,1553,597,1597 size=700x136
2026-12-02 12:03:31 UTC  CROP  P18 P18_c01.jpg scan_box=1147,1597,1335,1671 size=700x276
2026-12-02 12:03:31 UTC  CROP  P19 P19_c01.jpg scan_box=273,1747,461,1816 size=700x257
2026-12-02 12:03:31 UTC  CROP  P20 P20_c01.jpg scan_box=895,1749,1062,1810 size=700x256
2026-12-02 12:03:32 UTC  CROP  P23 P23_c01.jpg scan_box=376,2054,572,2112 size=700x207
2026-12-02 12:03:32 UTC  CROP  P24 P24_c01.jpg scan_box=574,2130,717,2194 size=700x313
2026-12-02 12:03:32 UTC  CROP  P26 P26_c01.jpg scan_box=47,988,248,1124 size=700x474 on=page.jpg
2026-12-02 12:05:39 UTC  READINGS  places=19 letters=37 seen_sha256=0be42649cf74a5e099d08409e8c265bf33ad6ea6150db83dae7b18d45838fc87
2026-12-02 12:07:50 UTC  CROP  P11 P11_c03.jpg scan_box=864,1095,967,1139 size=700x299
2026-12-02 12:07:50 UTC  CROP  P16 P16_c02.jpg scan_box=872,1474,995,1523 size=700x279
2026-12-02 12:07:50 UTC  CROP  P13 P13_c02.jpg scan_box=1175,1325,1325,1387 size=700x289
2026-12-02 12:14:29 UTC  CROP  P16 P16_c03.jpg scan_box=1114,1467,1191,1520 size=700x482
2026-12-02 12:15:54 UTC  APPLY  places=19 changed=9 page_sha256=1d91eb9689bc11a7323fa6d751c0a10e417a4664d57609fcba2b8988ef4fe5a5 answers_sha256=09803dcdf8324f08cb571335dfabfaeffa6a91b6f8f32c632ca97c006351b5a1 unknown_commands=0
2026-12-02 12:15:54 UTC  DONE  all conditions hold
2026-12-02 12:35:11 UTC  DONE  all conditions hold
```
