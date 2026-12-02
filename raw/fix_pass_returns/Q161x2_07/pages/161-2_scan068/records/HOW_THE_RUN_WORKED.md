# How the run worked: Q161x2_07_161-2_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_07_161-2_068

Page: cote 161-2, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:42 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=20
2026-12-02 12:21:11 UTC  CROP  P01 P01_c01.jpg scan_box=137,51,373,151 size=700x297
2026-12-02 12:21:11 UTC  CROP  P03 P03_c01.jpg scan_box=260,229,339,280 size=700x452
2026-12-02 12:21:12 UTC  CROP  P06 P06_c01.jpg scan_box=1514,215,1665,281 size=700x306
2026-12-02 12:21:12 UTC  CROP  P07 P07_c01.jpg scan_box=393,351,575,421 size=700x269
2026-12-02 12:21:12 UTC  CROP  P08 P08_c01.jpg scan_box=1016,359,1315,422 size=700x147
2026-12-02 12:21:12 UTC  CROP  P09 P09_c01.jpg scan_box=489,491,871,580 size=700x163
2026-12-02 12:21:12 UTC  CROP  P09 P09_c02.jpg scan_box=1136,481,1328,615 size=700x489
2026-12-02 12:21:12 UTC  CROP  P10 P10_c01.jpg scan_box=826,625,963,700 size=700x383
2026-12-02 12:21:13 UTC  CROP  P13 P13_c01.jpg scan_box=1449,702,1560,758 size=700x353
2026-12-02 12:21:13 UTC  CROP  P14 P14_c01.jpg scan_box=553,735,906,794 size=700x117
2026-12-02 12:21:13 UTC  CROP  P15 P15_c01.jpg scan_box=767,772,1096,841 size=700x147
2026-12-02 12:21:13 UTC  CROP  P16 P16_c01.jpg scan_box=1119,775,1207,825 size=700x398
2026-12-02 12:21:13 UTC  CROP  P17 P17_c01.jpg scan_box=874,841,970,887 size=700x335
2026-12-02 12:21:13 UTC  CROP  P20 P20_c01.jpg scan_box=976,1033,1225,1095 size=700x174
2026-12-02 12:21:13 UTC  CROP  P20 P20_c02.jpg scan_box=1039,1082,1286,1147 size=700x184
2026-12-02 12:21:14 UTC  CROP  P21 P21_c01.jpg scan_box=82,48,231,211 size=640x700 on=page.jpg
2026-12-02 12:22:56 UTC  READINGS  places=14 letters=26 seen_sha256=1f3654ac8d02c098aaae3de6308e0ced7496078ec9eb93ca2ba8bc7ed5518288
2026-12-02 12:24:22 UTC  CROP  P20 P20_c03.jpg scan_box=1166,1032,1303,1096 size=700x327
2026-12-02 12:26:41 UTC  APPLY  places=14 changed=4 page_sha256=54d9f9a6fa4b7594f1ec2677958d8b1bcf75c02236a56a3531ca5d9bd762e052 answers_sha256=c5cc8ea938d13930971694c7312e879d4c7e2628c39017d9aa9fd8fb15fea0b9 unknown_commands=0
2026-12-02 12:26:41 UTC  DONE  all conditions hold
2026-12-02 12:31:09 UTC  APPLY  places=14 changed=4 page_sha256=54d9f9a6fa4b7594f1ec2677958d8b1bcf75c02236a56a3531ca5d9bd762e052 answers_sha256=105dc84678d5345744742380e40638a1f309e986fc796389ed09f0a707b31dd0 unknown_commands=0
2026-12-02 12:31:09 UTC  DONE  all conditions hold
2026-12-02 12:32:08 UTC  DONE  all conditions hold
```
