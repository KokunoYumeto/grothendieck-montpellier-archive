# How the run worked: Q29_02_29_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_02_29_042

Page: cote 29, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:41 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-03 15:33:59 UTC  CROP  P01 P01_c01.jpg scan_box=464,1177,808,1524 size=694x700 on=page.jpg
2026-12-03 15:33:59 UTC  CROP  P01 P01_c02.jpg scan_box=750,1150,1170,1432 size=700x470 on=page.jpg
2026-12-03 15:34:00 UTC  CROP  P02 P02_c01.jpg scan_box=289,849,778,923 size=700x106
2026-12-03 15:34:00 UTC  CROP  P03 P03_c01.jpg scan_box=270,982,766,1161 size=700x253
2026-12-03 15:34:01 UTC  CROP  P04 P04_c01.jpg scan_box=221,1388,503,1596 size=700x516 on=G02
2026-12-03 15:34:01 UTC  CROP  P05 P05_c01.jpg scan_box=851,1388,1169,1603 size=700x473
2026-12-03 15:34:01 UTC  CROP  P06 P06_c01.jpg scan_box=1079,1592,1269,1683 size=700x335
2026-12-03 15:34:01 UTC  CROP  P07 P07_c01.jpg scan_box=698,1738,1071,1843 size=700x197
2026-12-03 15:34:02 UTC  CROP  P07 P07_c02.jpg scan_box=411,1844,830,2036 size=700x321
2026-12-03 15:34:02 UTC  CROP  P08 P08_c01.jpg scan_box=1208,1729,1578,1835 size=700x201
2026-12-03 15:34:02 UTC  CROP  P08 P08_c02.jpg scan_box=1293,1820,1654,1983 size=700x316
2026-12-03 15:34:02 UTC  CROP  P09 P09_c01.jpg scan_box=860,1870,1289,1990 size=700x196
2026-12-03 15:34:03 UTC  CROP  P09 P09_c02.jpg scan_box=997,1987,1598,2133 size=700x170
2026-12-03 15:35:29 UTC  READINGS  places=8 letters=16 seen_sha256=535cf5fce350db1f7e8266236864eeaa5d3ce3a57474932c18de18fa5f21324a
2026-12-03 15:36:48 UTC  CROP  P07 P07_c03.jpg scan_box=936,1755,997,1818 size=678x700
2026-12-03 15:36:49 UTC  CROP  P09 P09_c03.jpg scan_box=1049,1832,1135,1909 size=700x627
2026-12-03 15:38:39 UTC  APPLY  places=8 changed=8 page_sha256=3b485a2f3dd4fad055dda5d980dc4bb1ef966a0df0ac94f5544755b0af83600e answers_sha256=06bd9ac9fe13cdb44f757d677dc25cf162748831f6e139267c30f6ec3292d43b unknown_commands=0
2026-12-03 15:38:39 UTC  DONE  all conditions hold
2026-12-03 15:50:04 UTC  DONE  all conditions hold
```
