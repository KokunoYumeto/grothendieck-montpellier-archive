# How the run worked: Q84_14_84_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_14_84_148

Page: cote 84, scan 148. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:52 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-02 11:50:21 UTC  CROP  P01 P01_c01.jpg scan_box=110,40,520,183 size=700x244
2026-12-02 11:50:22 UTC  CROP  P02 P02_c01.jpg scan_box=392,173,585,328 size=700x562
2026-12-02 11:50:22 UTC  CROP  P02 P02_c02.jpg scan_box=745,201,1093,390 size=700x380
2026-12-02 11:50:22 UTC  CROP  P03 P03_c01.jpg scan_box=183,464,540,553 size=700x175
2026-12-02 11:50:22 UTC  CROP  P06 P06_c01.jpg scan_box=100,913,537,1254 size=700x546 on=page.jpg
2026-12-02 11:50:22 UTC  CROP  P08 P08_c01.jpg scan_box=531,1252,766,1327 size=700x223
2026-12-02 11:50:22 UTC  CROP  P09 P09_c01.jpg scan_box=813,1227,936,1337 size=700x626
2026-12-02 11:50:22 UTC  CROP  P10 P10_c01.jpg scan_box=1013,1229,1352,1322 size=700x192
2026-12-02 11:50:23 UTC  CROP  P11 P11_c01.jpg scan_box=673,1375,1062,1459 size=700x151
2026-12-02 11:50:23 UTC  CROP  P12 P12_c01.jpg scan_box=332,1648,703,1719 size=700x134
2026-12-02 11:50:23 UTC  CROP  P13 P13_c01.jpg scan_box=12,1771,560,1876 size=700x134
2026-12-02 11:50:23 UTC  CROP  P13 P13_c02.jpg scan_box=573,1759,854,1906 size=700x366
2026-12-02 11:50:23 UTC  CROP  P14 P14_c01.jpg scan_box=921,1871,1503,1971 size=700x120
2026-12-02 11:50:23 UTC  CROP  P15 P15_c01.jpg scan_box=1001,1987,1466,2078 size=700x137
2026-12-02 11:50:24 UTC  CROP  P16 P16_c01.jpg scan_box=101,1990,561,2103 size=700x172
2026-12-02 11:50:24 UTC  CROP  P16 P16_c02.jpg scan_box=164,2098,818,2271 size=700x185
2026-12-02 11:51:45 UTC  READINGS  places=13 letters=26 seen_sha256=b92efbbf1be1507fb67f9406b889bb6a93d2847c7a752d9d0e518a5c93f7a9b6
2026-12-02 11:53:04 UTC  CROP  P02 P02_c03.jpg scan_box=968,200,1105,301 size=700x516
2026-12-02 11:53:04 UTC  CROP  P13 P13_c03.jpg scan_box=1396,1752,1508,1850 size=700x612
2026-12-02 11:54:51 UTC  APPLY  places=13 changed=8 page_sha256=de56983fc9a19afc71fc4d688ce31ad467a62bad9287df3862f7e5679f4cfefb answers_sha256=66895dbe110b64f54cbd99f1193d196b24c7c6c055bd99fba087ddf486a138e1 unknown_commands=0
2026-12-02 11:54:51 UTC  DONE  all conditions hold
2026-12-02 12:23:31 UTC  DONE  all conditions hold
```
