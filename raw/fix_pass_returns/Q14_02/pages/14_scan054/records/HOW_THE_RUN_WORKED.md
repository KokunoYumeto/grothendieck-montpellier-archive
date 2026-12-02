# How the run worked: Q14_02_14_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_02_14_054

Page: cote 14, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:36 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-02 12:27:58 UTC  CROP  P01 P01_c01.jpg scan_box=517,198,968,292 size=700x146
2026-12-02 12:27:59 UTC  CROP  P02 P02_c01.jpg scan_box=255,294,519,379 size=700x225
2026-12-02 12:27:59 UTC  CROP  P03 P03_c01.jpg scan_box=262,385,681,501 size=700x194
2026-12-02 12:28:00 UTC  CROP  P08 P08_c01.jpg scan_box=1294,608,1521,685 size=700x237
2026-12-02 12:28:00 UTC  CROP  P11 P11_c01.jpg scan_box=1134,1254,1488,1333 size=700x156
2026-12-02 12:28:01 UTC  CROP  P12 P12_c01.jpg scan_box=263,1399,437,1486 size=700x350
2026-12-02 12:28:01 UTC  CROP  P13 P13_c01.jpg scan_box=1282,1465,1480,1548 size=700x293
2026-12-02 12:28:02 UTC  CROP  P15 P15_c01.jpg scan_box=752,1687,839,1753 size=700x531
2026-12-02 12:28:02 UTC  CROP  P16 P16_c01.jpg scan_box=849,1671,1558,1753 size=700x81
2026-12-02 12:28:03 UTC  CROP  P17 P17_c01.jpg scan_box=749,1765,1028,1854 size=700x223
2026-12-02 12:28:03 UTC  CROP  P18 P18_c01.jpg scan_box=643,1871,960,1971 size=700x221
2026-12-02 12:28:04 UTC  CROP  P19 P19_c01.jpg scan_box=1107,1857,1400,1951 size=700x225
2026-12-02 12:28:04 UTC  CROP  P20 P20_c01.jpg scan_box=565,1973,761,2044 size=700x254
2026-12-02 12:29:42 UTC  READINGS  places=14 letters=28 seen_sha256=d80a92cc1a046e0846fa152d8b08528b80ac1aa0d513203ad3e34995f3eea5d9
2026-12-02 12:29:59 UTC  CROP  X01 X01_c01.jpg scan_box=963,1004,1625,1088 size=700x89 on=page.jpg
2026-12-02 12:31:32 UTC  CROP  X02 X02_c01.jpg scan_box=210,1034,967,1142 size=700x100 on=page.jpg
2026-12-02 12:31:53 UTC  CROP  P16 P16_c02.jpg scan_box=248,1777,380,2080 size=305x700 on=G04
2026-12-02 12:32:56 UTC  APPLY  places=14 changed=11 page_sha256=f821c5b6bf2b0f92225ae5bc343e19ed5732ef3afef11e2c339873345e1ac197 answers_sha256=81b8d09b7fefc16dfe395d6e8083999ea5f7096ba62da181e0a856f477e037c9 unknown_commands=0
2026-12-02 12:32:56 UTC  DONE  all conditions hold
2026-12-02 12:48:10 UTC  DONE  all conditions hold
```
