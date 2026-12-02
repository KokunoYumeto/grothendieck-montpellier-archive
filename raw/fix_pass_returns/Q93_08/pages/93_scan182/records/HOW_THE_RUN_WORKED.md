# How the run worked: Q93_08_93_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_08_93_182

Page: cote 93, scan 182. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:38 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-02 11:51:38 UTC  CROP  P01 P01_c01.jpg scan_box=530,100,701,162 size=700x254
2026-12-02 11:51:38 UTC  CROP  P03 P03_c01.jpg scan_box=291,183,441,248 size=700x303
2026-12-02 11:51:38 UTC  CROP  P05 P05_c01.jpg scan_box=342,275,460,336 size=700x362
2026-12-02 11:51:38 UTC  CROP  P06 P06_c01.jpg scan_box=811,277,920,335 size=700x372
2026-12-02 11:51:38 UTC  CROP  P07 P07_c01.jpg scan_box=449,504,611,619 size=700x497
2026-12-02 11:51:39 UTC  CROP  P11 P11_c01.jpg scan_box=1029,773,1630,875 size=700x119
2026-12-02 11:51:39 UTC  CROP  P14 P14_c01.jpg scan_box=625,1187,1252,1285 size=700x109
2026-12-02 11:51:39 UTC  CROP  P14 P14_c02.jpg scan_box=862,1291,1288,1368 size=700x127
2026-12-02 11:51:39 UTC  CROP  P14 P14_c03.jpg scan_box=1236,1350,1643,1419 size=700x119
2026-12-02 11:51:39 UTC  CROP  P15 P15_c01.jpg scan_box=1204,1393,1492,1482 size=700x216
2026-12-02 11:51:39 UTC  CROP  P16 P16_c01.jpg scan_box=833,1546,1219,1645 size=700x180
2026-12-02 11:51:39 UTC  CROP  P16 P16_c02.jpg scan_box=1224,1546,1429,1640 size=700x321
2026-12-02 11:51:40 UTC  CROP  P16 P16_c03.jpg scan_box=1019,1635,1636,1730 size=700x108
2026-12-02 11:51:40 UTC  CROP  P17 P17_c01.jpg scan_box=282,1753,550,1827 size=700x193
2026-12-02 11:51:40 UTC  CROP  P18 P18_c01.jpg scan_box=1127,1735,1222,1787 size=700x383
2026-12-02 11:51:40 UTC  CROP  P25 P25_c01.jpg scan_box=15,2062,129,2139 size=700x473 on=page.jpg
2026-12-02 11:53:09 UTC  READINGS  places=15 letters=29 seen_sha256=9a279972a6e6b0542783a33faef6a5122982401b9e5b7dc2f54d15bd9df9bfce
2026-12-02 11:54:37 UTC  CROP  P25 P25_c02.jpg scan_box=151,144,258,247 size=700x674 on=page.jpg
2026-12-02 11:54:37 UTC  CROP  X01 X01_c01.jpg scan_box=804,894,1329,999 size=700x140 on=G02
2026-12-02 11:54:38 UTC  CROP  X02 X02_c01.jpg scan_box=1222,1798,1429,1910 size=700x379 on=G04
2026-12-02 11:57:28 UTC  APPLY  places=15 changed=9 page_sha256=8ce0718d53e1aff0f736c5dc205546e5634fa5f1267662b0c0f68a5e8deca865 answers_sha256=8e84bbf04b788a643a58f91f95aad668ce975741f9848d1aae2765469e887ff8 unknown_commands=0
2026-12-02 11:57:28 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  APPLY  places=15 changed=9 page_sha256=8ce0718d53e1aff0f736c5dc205546e5634fa5f1267662b0c0f68a5e8deca865 answers_sha256=e8b42129dd8252c390a759fc2b2d8b4d380ded9f7baa9948322c3a92d4e2e466 unknown_commands=0
2026-12-02 12:09:31 UTC  DONE  all conditions hold
2026-12-02 12:11:02 UTC  DONE  all conditions hold
```
