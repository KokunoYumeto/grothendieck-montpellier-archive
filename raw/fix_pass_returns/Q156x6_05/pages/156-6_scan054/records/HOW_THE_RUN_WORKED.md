# How the run worked: Q156x6_05_156-6_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_05_156-6_054

Page: cote 156-6, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 12:54:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:48:56 UTC  PLACES  places=19 pictures=5 his=5 placed_by_map=21
2026-12-03 12:50:02 UTC  CROP  P01 P01_c01.jpg scan_box=245,112,710,191 size=700x119
2026-12-03 12:50:02 UTC  CROP  P03 P03_c01.jpg scan_box=606,333,1209,408 size=700x87
2026-12-03 12:50:03 UTC  CROP  P04 P04_c01.jpg scan_box=271,429,420,507 size=700x366
2026-12-03 12:50:03 UTC  CROP  P05 P05_c01.jpg scan_box=975,400,1334,495 size=700x185
2026-12-03 12:50:03 UTC  CROP  P06 P06_c01.jpg scan_box=263,501,346,600 size=587x700
2026-12-03 12:50:04 UTC  CROP  P07 P07_c01.jpg scan_box=346,513,605,586 size=700x197
2026-12-03 12:50:04 UTC  CROP  P09 P09_c01.jpg scan_box=1322,473,1457,546 size=700x379
2026-12-03 12:50:05 UTC  CROP  P10 P10_c01.jpg scan_box=706,553,941,668 size=700x343
2026-12-03 12:50:05 UTC  CROP  P11 P11_c01.jpg scan_box=1393,636,1630,726 size=700x266
2026-12-03 12:50:05 UTC  CROP  P12 P12_c01.jpg scan_box=743,735,823,809 size=700x648
2026-12-03 12:50:06 UTC  CROP  P16 P16_c01.jpg scan_box=1097,1516,1266,1612 size=700x398
2026-12-03 12:50:06 UTC  CROP  P17 P17_c01.jpg scan_box=701,1682,813,1736 size=700x338
2026-12-03 12:50:06 UTC  CROP  P18 P18_c01.jpg scan_box=279,1789,405,1872 size=700x461
2026-12-03 12:50:07 UTC  CROP  P19 P19_c01.jpg scan_box=427,1754,568,1867 size=700x561
2026-12-03 12:50:07 UTC  CROP  P21 P21_c01.jpg scan_box=269,2065,399,2138 size=700x393
2026-12-03 12:51:21 UTC  CROP  P08 P08_c01.jpg scan_box=770,467,1186,546 size=700x133
2026-12-03 12:51:22 UTC  CROP  P21 P21_c02.jpg scan_box=443,2026,546,2128 size=700x693
2026-12-03 12:51:47 UTC  READINGS  places=19 letters=35 seen_sha256=73c133e59628bcfb15d93037b556e7882a00d5482bad3c794e73d0fd6f54285d
2026-12-03 12:53:06 UTC  CROP  P18 P18_c02.jpg scan_box=619,1489,740,1547 size=700x336
2026-12-03 12:53:06 UTC  CROP  P18 P18_c03.jpg scan_box=1076,1655,1177,1721 size=700x457
2026-12-03 12:54:09 UTC  APPLY  places=19 changed=10 page_sha256=2259f60a7c0d1e252c560fcd648991d6f715cec055dbce930362fa8fcf4a85d4 answers_sha256=214c138677981d4430953e03eea6fbd9aef4927a46f789555cf19678eae4ad2e unknown_commands=0
2026-12-03 12:54:09 UTC  DONE  all conditions hold
```
