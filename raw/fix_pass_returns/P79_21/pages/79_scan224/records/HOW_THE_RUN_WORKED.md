# How the run worked: P79_21_79_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_21_79_224

Page: cote 79, scan 224. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:07 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 18:42:59 UTC  CROP  P01 P01_c01.jpg scan_box=949,85,1171,189 size=700x328
2026-12-01 18:43:00 UTC  CROP  P02 P02_c01.jpg scan_box=296,328,391,380 size=700x383
2026-12-01 18:43:02 UTC  CROP  P03 P03_c01.jpg scan_box=1095,411,1264,509 size=700x406
2026-12-01 18:43:04 UTC  CROP  P03 P03_c02.jpg scan_box=1068,483,1503,611 size=700x206
2026-12-01 18:43:06 UTC  CROP  P04 P04_c01.jpg scan_box=738,707,999,822 size=700x308
2026-12-01 18:43:08 UTC  CROP  P04 P04_c02.jpg scan_box=732,801,1187,915 size=700x175
2026-12-01 18:43:09 UTC  CROP  P05 P05_c01.jpg scan_box=389,1062,742,1168 size=700x210
2026-12-01 18:43:10 UTC  CROP  P05 P05_c02.jpg scan_box=801,1062,1116,1144 size=700x182
2026-12-01 18:43:10 UTC  CROP  P05 P05_c03.jpg scan_box=1207,1062,1659,1174 size=700x173
2026-12-01 18:43:12 UTC  CROP  P06 P06_c01.jpg scan_box=1144,1155,1658,1275 size=700x163
2026-12-01 18:43:13 UTC  CROP  P07 P07_c01.jpg scan_box=1524,1450,1643,1530 size=700x471
2026-12-01 18:43:14 UTC  CROP  P07 P07_c02.jpg scan_box=1020,1540,1658,1635 size=700x104
2026-12-01 18:43:15 UTC  CROP  P08 P08_c01.jpg scan_box=1233,1615,1437,1697 size=700x281
2026-12-01 18:43:15 UTC  CROP  P11 P11_c01.jpg scan_box=905,1693,1066,1782 size=700x387
2026-12-01 18:43:16 UTC  CROP  P12 P12_c01.jpg scan_box=678,1801,874,1895 size=700x336
2026-12-01 18:43:16 UTC  CROP  P13 P13_c01.jpg scan_box=247,1898,619,1986 size=700x166
2026-12-01 18:43:16 UTC  CROP  P14 P14_c01.jpg scan_box=653,1878,1272,1955 size=700x87 on=G05
2026-12-01 18:43:17 UTC  CROP  P15 P15_c01.jpg scan_box=1382,2055,1552,2144 size=700x366
2026-12-01 18:43:17 UTC  CROP  P16 P16_c01.jpg scan_box=22,23,487,288 size=700x399 on=G01
2026-12-01 18:43:18 UTC  CROP  P16 P16_c02.jpg scan_box=17,220,314,568 size=597x700 on=G01
2026-12-01 18:43:18 UTC  CROP  P17 P17_c01.jpg scan_box=40,1490,529,1738 size=700x355 on=G04
2026-12-01 18:43:18 UTC  CROP  P17 P17_c02.jpg scan_box=535,1575,986,1691 size=700x180 on=G04
2026-12-02 07:58:18 UTC  CROP  P14 P14_c02.jpg scan_box=1047,1874,1264,1947 size=700x235 on=G05
2026-12-02 07:58:18 UTC  CROP  P16 P16_c03.jpg scan_box=13,38,503,322 size=700x406 on=G01
2026-12-02 07:58:59 UTC  READINGS  places=15 letters=30 seen_sha256=95e8f8fd7d30e3af8d3fe8c186b7a607b39a2e191544e6471af2a3f447555652
2026-12-02 08:02:43 UTC  APPLY  places=15 changed=9 page_sha256=73c507690232c7a8698f8f458147cb999152df5bf468af7182cdd16dd52bff89 answers_sha256=b273e47659a9280e162afcd8f59ced01d18fcf8aca35acaafa9d90a1bef19b9f unknown_commands=0
2026-12-02 08:02:43 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:04:40 UTC  CROP  X01 X01_c01.jpg scan_box=1523,1679,1662,1785 size=700x534 on=G03
2026-12-02 08:06:00 UTC  APPLY  places=15 changed=9 page_sha256=73c507690232c7a8698f8f458147cb999152df5bf468af7182cdd16dd52bff89 answers_sha256=b273e47659a9280e162afcd8f59ced01d18fcf8aca35acaafa9d90a1bef19b9f unknown_commands=0
2026-12-02 08:06:00 UTC  DONE  all conditions hold
2026-12-02 08:28:35 UTC  APPLY  places=15 changed=9 page_sha256=73c507690232c7a8698f8f458147cb999152df5bf468af7182cdd16dd52bff89 answers_sha256=392a8619cdd52b7682ba5a4a451a195db27b4bc8febff72834e906bf6992ef8d unknown_commands=0
2026-12-02 08:28:35 UTC  DONE  all conditions hold
2026-12-02 08:29:59 UTC  APPLY  places=15 changed=10 page_sha256=9159317ae73cb240015835e72a47b70d823c8e6110bdb584abd8c6c331464072 answers_sha256=652643569bbf71578fcc46187483ff20a57d51da41f764eb501220dc7ee3fb6b unknown_commands=0
2026-12-02 08:29:59 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
