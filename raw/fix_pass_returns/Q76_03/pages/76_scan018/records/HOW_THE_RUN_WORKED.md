# How the run worked: Q76_03_76_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_03_76_018

Page: cote 76, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:47:29 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=21
2026-12-02 09:48:43 UTC  CROP  P01 P01_c01.jpg scan_box=296,105,540,186 size=700x232
2026-12-02 09:48:43 UTC  CROP  P01 P01_c02.jpg scan_box=1268,18,1463,134 size=700x416
2026-12-02 09:48:43 UTC  CROP  P02 P02_c01.jpg scan_box=546,323,938,389 size=700x118
2026-12-02 09:48:44 UTC  CROP  P03 P03_c01.jpg scan_box=234,596,344,658 size=700x395
2026-12-02 09:48:44 UTC  CROP  P05 P05_c01.jpg scan_box=738,553,1067,653 size=700x213
2026-12-02 09:48:44 UTC  CROP  P06 P06_c01.jpg scan_box=1134,635,1603,722 size=700x130
2026-12-02 09:48:44 UTC  CROP  P10 P10_c01.jpg scan_box=1458,1036,1661,1115 size=700x272
2026-12-02 09:48:44 UTC  CROP  P16 P16_c01.jpg scan_box=771,1662,1015,1727 size=700x186
2026-12-02 09:48:44 UTC  CROP  P17 P17_c01.jpg scan_box=1193,1624,1355,1711 size=700x376
2026-12-02 09:48:44 UTC  CROP  P18 P18_c01.jpg scan_box=1377,1660,1637,1728 size=700x183
2026-12-02 09:48:45 UTC  CROP  P19 P19_c01.jpg scan_box=1390,1814,1519,1901 size=700x472
2026-12-02 09:48:45 UTC  CROP  P21 P21_c01.jpg scan_box=864,2159,1131,2227 size=700x178
2026-12-02 09:48:45 UTC  CROP  P21 P21_c02.jpg scan_box=1012,2261,1278,2340 size=700x208
2026-12-02 09:48:45 UTC  CROP  P22 P22_c01.jpg scan_box=1318,151,1680,230 size=700x153 on=G01
2026-12-02 09:48:45 UTC  CROP  P22 P22_c02.jpg scan_box=979,256,1347,328 size=700x137 on=G01
2026-12-02 09:48:45 UTC  CROP  P22 P22_c03.jpg scan_box=1335,248,1677,327 size=700x162 on=G01
2026-12-02 09:50:27 UTC  READINGS  places=15 letters=29 seen_sha256=2d3be62fe858911a56d43befcd9ad481d2116c4f98b56aba851fe1413a2ba089
2026-12-02 09:51:26 UTC  CROP  P04 P04_c01.jpg scan_box=452,575,710,699 size=700x336 on=G02
2026-12-02 09:51:27 UTC  CROP  P21 P21_c03.jpg scan_box=719,2252,995,2335 size=700x211
2026-12-02 09:51:27 UTC  CROP  X01 X01_c01.jpg scan_box=1430,1573,1627,1641 size=700x242 on=G04
2026-12-02 09:51:27 UTC  CROP  X02 X02_c01.jpg scan_box=1002,1557,1285,1628 size=700x176 on=G04
2026-12-02 09:51:27 UTC  CROP  X03 X03_c01.jpg scan_box=1280,1177,1494,1257 size=700x262 on=G03
2026-12-02 09:54:26 UTC  APPLY  places=15 changed=4 page_sha256=78ce3c76318f33e27169ea91ad1cb2b843ddcb3831837edfed591190633d1332 answers_sha256=c86490c044ffc70f3aa0ba99758d5edc05abf2a6122b0b294470f6053d6fe18f unknown_commands=0
2026-12-02 09:54:26 UTC  DONE  all conditions hold
2026-12-02 10:02:52 UTC  DONE  all conditions hold
```
