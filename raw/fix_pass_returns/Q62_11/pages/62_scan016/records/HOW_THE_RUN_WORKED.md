# How the run worked: Q62_11_62_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_11_62_016

Page: cote 62, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:55 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=19
2026-12-02 12:05:24 UTC  CROP  P01 P01_c01.jpg scan_box=588,142,737,225 size=700x390
2026-12-02 12:05:24 UTC  CROP  P01 P01_c02.jpg scan_box=815,135,918,214 size=700x537
2026-12-02 12:05:24 UTC  CROP  P02 P02_c01.jpg scan_box=571,312,728,390 size=700x348
2026-12-02 12:05:24 UTC  CROP  P03 P03_c01.jpg scan_box=749,578,870,656 size=700x451
2026-12-02 12:05:25 UTC  CROP  P05 P05_c01.jpg scan_box=773,979,978,1067 size=700x300
2026-12-02 12:05:25 UTC  CROP  P07 P07_c01.jpg scan_box=696,1129,901,1250 size=700x413
2026-12-02 12:05:25 UTC  CROP  P08 P08_c01.jpg scan_box=313,1263,528,1348 size=700x277
2026-12-02 12:05:25 UTC  CROP  P09 P09_c01.jpg scan_box=1232,1217,1376,1301 size=700x408
2026-12-02 12:05:25 UTC  CROP  P10 P10_c01.jpg scan_box=742,1313,1134,1405 size=700x164
2026-12-02 12:05:26 UTC  CROP  P11 P11_c01.jpg scan_box=331,1438,560,1519 size=700x248
2026-12-02 12:05:26 UTC  CROP  P12 P12_c01.jpg scan_box=1153,1373,1656,1485 size=700x156
2026-12-02 12:05:26 UTC  CROP  P14 P14_c01.jpg scan_box=817,1597,954,1667 size=700x358
2026-12-02 12:05:26 UTC  CROP  P17 P17_c01.jpg scan_box=925,1849,1318,1931 size=700x146
2026-12-02 12:05:26 UTC  CROP  P18 P18_c01.jpg scan_box=398,1938,471,2020 size=623x700
2026-12-02 12:05:26 UTC  CROP  P20 P20_c01.jpg scan_box=33,1093,187,1230 size=700x623 on=G04
2026-12-02 12:05:27 UTC  CROP  X01 X01_c01.jpg scan_box=527,856,669,942 size=700x424 on=G04
2026-12-02 12:07:59 UTC  READINGS  places=15 letters=27 seen_sha256=58ce86c16ae4c9ba659d6facd498962512ad21f7aec98d1ba9cd6e7ea6b3fcc1
2026-12-02 12:11:03 UTC  CROP  P03 P03_c02.jpg scan_box=560,579,733,660 size=700x328
2026-12-02 12:11:03 UTC  CROP  X01 X01_c02.jpg scan_box=540,241,888,300 size=700x119 on=G02
2026-12-02 12:12:57 UTC  APPLY  places=15 changed=10 page_sha256=2f3cf916ddfedd702b7d181384d8de31d194a9182fc6c9062cc1861c03495013 answers_sha256=370ad82058208bb2886cd5858dbb9aa6be88da0a76553ca490844892759c3590 unknown_commands=0
2026-12-02 12:12:57 UTC  DONE  all conditions hold
2026-12-02 12:21:31 UTC  DONE  all conditions hold
```
