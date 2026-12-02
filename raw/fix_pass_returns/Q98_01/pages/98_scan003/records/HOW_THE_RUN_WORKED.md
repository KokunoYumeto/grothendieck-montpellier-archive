# How the run worked: Q98_01_98_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_01_98_003

Page: cote 98, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 10:11:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:54 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=18
2026-12-02 09:28:28 UTC  CROP  P01 P01_c01.jpg scan_box=19,122,275,206 size=700x230 on=page.jpg
2026-12-02 09:28:28 UTC  CROP  P02 P02_c01.jpg scan_box=170,325,407,410 size=700x251
2026-12-02 09:28:29 UTC  CROP  P02 P02_c02.jpg scan_box=645,328,795,401 size=700x341
2026-12-02 09:28:29 UTC  CROP  P03 P03_c01.jpg scan_box=169,494,417,571 size=700x217
2026-12-02 09:28:29 UTC  CROP  P04 P04_c01.jpg scan_box=188,569,451,682 size=700x301
2026-12-02 09:28:29 UTC  CROP  P04 P04_c02.jpg scan_box=523,565,876,676 size=700x220
2026-12-02 09:28:29 UTC  CROP  P05 P05_c01.jpg scan_box=309,760,721,851 size=700x155
2026-12-02 09:28:29 UTC  CROP  P05 P05_c02.jpg scan_box=912,766,1134,859 size=700x293
2026-12-02 09:28:30 UTC  CROP  P06 P06_c01.jpg scan_box=216,915,580,997 size=700x158
2026-12-02 09:28:30 UTC  CROP  P07 P07_c01.jpg scan_box=748,891,891,984 size=700x455
2026-12-02 09:28:30 UTC  CROP  P08 P08_c01.jpg scan_box=1022,905,1379,977 size=700x141
2026-12-02 09:28:57 UTC  CROP  P10 P10_c01.jpg scan_box=950,1081,1044,1174 size=700x693
2026-12-02 09:28:57 UTC  CROP  P11 P11_c01.jpg scan_box=1064,1081,1230,1190 size=700x460
2026-12-02 09:28:58 UTC  CROP  P12 P12_c01.jpg scan_box=1383,1075,1548,1188 size=700x479
2026-12-02 09:28:58 UTC  CROP  P13 P13_c01.jpg scan_box=360,1203,491,1275 size=700x385
2026-12-02 09:28:58 UTC  CROP  P14 P14_c01.jpg scan_box=163,1439,450,1554 size=700x280
2026-12-02 09:28:58 UTC  CROP  P15 P15_c01.jpg scan_box=673,1433,857,1517 size=700x320
2026-12-02 09:28:58 UTC  CROP  P16 P16_c01.jpg scan_box=303,1606,416,1714 size=700x669
2026-12-02 09:28:58 UTC  CROP  P17 P17_c01.jpg scan_box=666,1592,904,1677 size=700x250
2026-12-02 09:28:58 UTC  CROP  P17 P17_c02.jpg scan_box=662,1682,755,1788 size=614x700
2026-12-02 09:28:59 UTC  CROP  P18 P18_c01.jpg scan_box=1088,1703,1381,1784 size=700x194
2026-12-02 09:28:59 UTC  CROP  P18 P18_c02.jpg scan_box=1082,1848,1402,1940 size=700x201
2026-12-02 09:28:59 UTC  CROP  P19 P19_c01.jpg scan_box=1380,49,1678,244 size=700x458 on=page.jpg
2026-12-02 09:29:43 UTC  READINGS  places=19 letters=34 seen_sha256=4a55cd85589500c84c243588b06c29218ceb242c62646273a861a6e2286eb342
2026-12-02 09:30:38 UTC  CROP  P18 P18_c03.jpg scan_box=895,1761,1030,1853 size=700x477
2026-12-02 09:30:38 UTC  CROP  P18 P18_c04.jpg scan_box=1274,1828,1575,1947 size=700x277 on=page.jpg
2026-12-02 09:32:40 UTC  APPLY  places=19 changed=15 page_sha256=243fd4d1f71f39ecedb824514311452039e487e815f484dbf28626e99dba720e answers_sha256=ddeddd4ada8cb09d68e132a5ebb09809a31eccf819386a67d1b4304cf03f3647 unknown_commands=0
2026-12-02 09:32:41 UTC  DONE  all conditions hold
2026-12-02 10:11:20 UTC  DONE  all conditions hold
```
