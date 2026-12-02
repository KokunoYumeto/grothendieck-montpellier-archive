# How the run worked: Q117_03_117_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_03_117_023

Page: cote 117, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 20:09:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 20:02:06 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=11
2026-12-02 20:03:24 UTC  CROP  P01 P01_c01.jpg scan_box=107,63,239,219 size=592x700 on=page.jpg
2026-12-02 20:03:24 UTC  CROP  P03 P03_c01.jpg scan_box=1050,215,1560,312 size=700x133
2026-12-02 20:03:24 UTC  CROP  P05 P05_c01.jpg scan_box=553,696,813,778 size=700x221
2026-12-02 20:03:24 UTC  CROP  P07 P07_c01.jpg scan_box=433,941,584,1037 size=700x445
2026-12-02 20:03:25 UTC  CROP  P08 P08_c01.jpg scan_box=525,1082,845,1183 size=700x221
2026-12-02 20:03:25 UTC  CROP  P09 P09_c01.jpg scan_box=271,1356,418,1482 size=700x600
2026-12-02 20:03:25 UTC  CROP  P10 P10_c01.jpg scan_box=658,1513,912,1608 size=700x262
2026-12-02 20:03:25 UTC  CROP  P10 P10_c02.jpg scan_box=1056,1509,1393,1649 size=700x291
2026-12-02 20:03:25 UTC  CROP  P10 P10_c03.jpg scan_box=1455,1490,1666,1621 size=700x435
2026-12-02 20:03:25 UTC  CROP  P11 P11_c01.jpg scan_box=705,1966,1049,2193 size=700x462 on=page.jpg
2026-12-02 20:03:26 UTC  CROP  P13 P13_c01.jpg scan_box=749,2049,1057,2197 size=700x336 on=page.jpg
2026-12-02 20:03:26 UTC  CROP  P15 P15_c01.jpg scan_box=979,2159,1355,2264 size=700x195
2026-12-02 20:03:26 UTC  CROP  P16 P16_c01.jpg scan_box=11,390,303,945 size=368x700 on=page.jpg
2026-12-02 20:03:26 UTC  CROP  P18 P18_c01.jpg scan_box=19,1531,295,1719 size=700x477 on=page.jpg
2026-12-02 20:03:26 UTC  CROP  P11 P11_c02.jpg scan_box=315,1958,686,2174 size=700x408 on=page.jpg
2026-12-02 20:04:35 UTC  CROP  P10 P10_c04.jpg scan_box=1238,1555,1499,1668 size=700x303
2026-12-02 20:04:52 UTC  READINGS  places=12 letters=21 seen_sha256=ecb96eed86bda31058a4e0f87d4c03e06467844f7899e4b6e218674cf6356a57
2026-12-02 20:08:32 UTC  APPLY  places=12 changed=7 page_sha256=97b781347ffb24852c11cdb18b39028cbf7c09ed6dc67cb32e39558f295c85ae answers_sha256=c283629a4b2b0ea170b2f5bb85211bbbd8a31aca18bc0c5ec254f3805019b74f unknown_commands=0
2026-12-02 20:08:32 UTC  DONE  all conditions hold
2026-12-02 20:09:13 UTC  DONE  all conditions hold
```
