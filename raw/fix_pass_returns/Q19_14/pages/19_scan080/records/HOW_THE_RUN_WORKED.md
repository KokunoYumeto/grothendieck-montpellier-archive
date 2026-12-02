# How the run worked: Q19_14_19_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_14_19_080

Page: cote 19, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:33 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-02 09:12:39 UTC  CROP  P01 P01_c01.jpg scan_box=385,535,583,637 size=700x361
2026-12-02 09:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=1008,532,1108,612 size=700x560
2026-12-02 09:12:40 UTC  CROP  P03 P03_c01.jpg scan_box=286,1233,663,1324 size=700x169
2026-12-02 09:12:40 UTC  CROP  P04 P04_c01.jpg scan_box=597,1283,1002,1397 size=700x197
2026-12-02 09:12:40 UTC  CROP  P05 P05_c01.jpg scan_box=1107,1360,1401,1436 size=700x181
2026-12-02 09:12:40 UTC  CROP  P06 P06_c01.jpg scan_box=513,1501,740,1599 size=700x302
2026-12-02 09:12:40 UTC  CROP  P07 P07_c01.jpg scan_box=747,1498,878,1583 size=700x454
2026-12-02 09:12:40 UTC  CROP  P08 P08_c01.jpg scan_box=269,1618,437,1702 size=700x350
2026-12-02 09:12:41 UTC  CROP  P09 P09_c01.jpg scan_box=1056,1532,1472,1675 size=700x241
2026-12-02 09:12:41 UTC  CROP  P10 P10_c01.jpg scan_box=1393,1719,1564,1829 size=700x450
2026-12-02 09:12:41 UTC  CROP  P11 P11_c01.jpg scan_box=1033,1831,1397,1937 size=700x204
2026-12-02 09:12:41 UTC  CROP  P12 P12_c01.jpg scan_box=589,1966,713,2041 size=700x423
2026-12-02 09:12:41 UTC  CROP  P13 P13_c01.jpg scan_box=883,1935,1420,2044 size=700x142
2026-12-02 09:12:41 UTC  CROP  P15 P15_c01.jpg scan_box=1494,1948,1671,2044 size=700x380
2026-12-02 09:12:42 UTC  CROP  P16 P16_c01.jpg scan_box=530,2052,709,2122 size=700x274
2026-12-02 09:12:42 UTC  CROP  X01 X01_c01.jpg scan_box=883,1759,1162,1852 size=700x233 on=G04
2026-12-02 09:14:40 UTC  READINGS  places=17 letters=33 seen_sha256=4a4546e8e61451d0d4791912c3b8b3f508eec0a1d3c905a729da5b9c052256bf
2026-12-02 09:15:57 UTC  CROP  P18 P18_c01.jpg scan_box=1327,932,1571,1039 size=700x307 on=G02
2026-12-02 09:17:40 UTC  APPLY  places=17 changed=6 page_sha256=4ad9cec430bf6ade6cde1ab85143d2d30cf2e46ddbada9e8cc47902b1fb57ae1 answers_sha256=380f967de086eeacd584e0f02eb27794e2cbd307700e96eb2ead192d770bbcd1 unknown_commands=0
2026-12-02 09:17:40 UTC  DONE  all conditions hold
2026-12-02 09:30:33 UTC  APPLY  places=17 changed=6 page_sha256=4ad9cec430bf6ade6cde1ab85143d2d30cf2e46ddbada9e8cc47902b1fb57ae1 answers_sha256=e356ac5b6c0109b2d024bf8b438ee48169f5c4d18a6be61987aa6eaedebc24a1 unknown_commands=0
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:33:10 UTC  DONE  all conditions hold
```
