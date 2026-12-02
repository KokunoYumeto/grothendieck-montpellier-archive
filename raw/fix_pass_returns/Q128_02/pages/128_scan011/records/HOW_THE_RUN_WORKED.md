# How the run worked: Q128_02_128_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_02_128_011

Page: cote 128, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:56 UTC.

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
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:36 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-02 12:57:07 UTC  CROP  P02 P02_c01.jpg scan_box=1159,201,1308,292 size=700x428
2026-12-02 12:57:07 UTC  CROP  P03 P03_c01.jpg scan_box=344,403,450,496 size=700x614
2026-12-02 12:57:07 UTC  CROP  P04 P04_c01.jpg scan_box=629,405,792,515 size=700x472
2026-12-02 12:57:08 UTC  CROP  P05 P05_c01.jpg scan_box=1227,401,1409,467 size=700x254
2026-12-02 12:57:08 UTC  CROP  P06 P06_c01.jpg scan_box=445,642,911,758 size=700x174
2026-12-02 12:57:08 UTC  CROP  P06 P06_c02.jpg scan_box=321,789,874,934 size=700x184
2026-12-02 12:57:08 UTC  CROP  P08 P08_c01.jpg scan_box=1003,454,1281,555 size=700x254
2026-12-02 12:57:08 UTC  CROP  P09 P09_c01.jpg scan_box=407,1274,553,1354 size=700x384
2026-12-02 12:57:09 UTC  CROP  P10 P10_c01.jpg scan_box=1396,1299,1620,1385 size=700x269
2026-12-02 12:57:09 UTC  CROP  P11 P11_c01.jpg scan_box=1087,1429,1380,1501 size=700x172
2026-12-02 12:57:09 UTC  CROP  P12 P12_c01.jpg scan_box=725,1532,1261,1646 size=700x149
2026-12-02 12:57:09 UTC  CROP  P13 P13_c01.jpg scan_box=903,1673,1343,1771 size=700x156
2026-12-02 12:57:10 UTC  CROP  P14 P14_c01.jpg scan_box=965,1800,1445,1893 size=700x136
2026-12-02 12:57:10 UTC  CROP  P16 P16_c01.jpg scan_box=756,1928,825,2015 size=555x700
2026-12-02 12:59:19 UTC  CROP  P08 P08_c02.jpg scan_box=941,1047,1197,1149 size=700x279
2026-12-02 12:59:19 UTC  CROP  P13 P13_c02.jpg scan_box=1453,1627,1650,1795 size=700x597
2026-12-02 13:01:00 UTC  READINGS  places=15 letters=28 seen_sha256=a9c9c81a8ab21635e4abce7375251e5675af4b91073e163003ec539506722f07
2026-12-02 13:02:14 UTC  CROP  P08 P08_c03.jpg scan_box=1092,1044,1180,1139 size=648x700
2026-12-02 13:02:15 UTC  CROP  P05 P05_c02.jpg scan_box=584,302,758,374 size=700x290
2026-12-02 13:06:29 UTC  APPLY  places=15 changed=6 page_sha256=1903f96cf92597d69a479c1c0ff91a881e37f0f37f0f6d867958fb4adc65461a answers_sha256=d87f495bb92e984752944d7f158685a22b4b35d2e05639cd2ffe6b17ed1d6ca3 unknown_commands=0
2026-12-02 13:06:30 UTC  DONE  all conditions hold
2026-12-02 13:10:56 UTC  APPLY  places=15 changed=6 page_sha256=93a60ec407900d774dcb83be39c5e29289d3754d3f46977723100585684db31e answers_sha256=d4617be3ae48a4271a9b984ca82514e4d37c5904aaaa8e9038412ae020bb0be1 unknown_commands=0
2026-12-02 13:10:56 UTC  DONE  all conditions hold
2026-12-02 13:14:56 UTC  DONE  all conditions hold
```
