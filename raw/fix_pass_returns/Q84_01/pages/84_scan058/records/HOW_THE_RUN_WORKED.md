# How the run worked: Q84_01_84_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_01_84_058

Page: cote 84, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:28 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=32
2026-12-02 11:33:49 UTC  CROP  P03 P03_c01.jpg scan_box=1441,65,1591,133 size=700x317
2026-12-02 11:33:49 UTC  CROP  P06 P06_c01.jpg scan_box=1147,274,1275,328 size=700x295
2026-12-02 11:33:50 UTC  CROP  P07 P07_c01.jpg scan_box=507,373,754,461 size=700x249
2026-12-02 11:33:50 UTC  CROP  P09 P09_c01.jpg scan_box=207,579,496,660 size=700x196
2026-12-02 11:33:50 UTC  CROP  P10 P10_c01.jpg scan_box=351,624,621,754 size=700x337
2026-12-02 11:33:50 UTC  CROP  P10 P10_c02.jpg scan_box=1088,770,1576,875 size=700x151
2026-12-02 11:33:50 UTC  CROP  P11 P11_c01.jpg scan_box=665,924,1019,1027 size=700x204
2026-12-02 11:33:50 UTC  CROP  P12 P12_c01.jpg scan_box=1085,910,1324,993 size=700x243
2026-12-02 11:33:51 UTC  CROP  P13 P13_c01.jpg scan_box=1352,889,1640,987 size=700x238
2026-12-02 11:33:51 UTC  CROP  P14 P14_c01.jpg scan_box=531,1032,693,1132 size=700x432 on=G04
2026-12-02 11:33:51 UTC  CROP  P15 P15_c01.jpg scan_box=961,1010,1373,1106 size=700x163 on=G04
2026-12-02 11:33:51 UTC  CROP  P16 P16_c01.jpg scan_box=464,1124,910,1242 size=700x185 on=G04
2026-12-02 11:33:51 UTC  CROP  P19 P19_c01.jpg scan_box=543,1353,1125,1458 size=700x126
2026-12-02 11:33:51 UTC  CROP  P22 P22_c01.jpg scan_box=399,1807,1048,1958 size=700x163
2026-12-02 11:33:52 UTC  CROP  P23 P23_c01.jpg scan_box=245,2086,385,2162 size=700x380
2026-12-02 11:33:52 UTC  CROP  P24 P24_c01.jpg scan_box=442,2027,732,2193 size=700x401
2026-12-02 11:33:52 UTC  CROP  P25 P25_c01.jpg scan_box=519,2175,916,2259 size=700x148
2026-12-02 11:33:52 UTC  CROP  P26 P26_c01.jpg scan_box=858,2218,938,2285 size=700x586
2026-12-02 11:33:52 UTC  CROP  P27 P27_c01.jpg scan_box=931,2213,1119,2281 size=700x253
2026-12-02 11:33:52 UTC  CROP  P34 P34_c01.jpg scan_box=1054,1449,1660,1640 size=700x221 on=G04
2026-12-02 11:33:53 UTC  CROP  P34 P34_c02.jpg scan_box=1021,1566,1639,1702 size=700x154 on=G05
2026-12-02 11:33:53 UTC  CROP  P34 P34_c03.jpg scan_box=1238,1705,1623,2059 size=700x644 on=G05
2026-12-02 11:35:08 UTC  READINGS  places=19 letters=37 seen_sha256=77e91115a01a0909fd406c86c6999e75dd97c8734fc0c875173c78057c632e94
2026-12-02 11:36:55 UTC  CROP  P24 P24_c02.jpg scan_box=935,2002,1249,2176 size=700x388
2026-12-02 11:38:19 UTC  APPLY  places=19 changed=12 page_sha256=f81c132449fcbac7a43fa6c488eb0c92338f2533bfdf72dc652bcfea4d234737 answers_sha256=fe72b4b60ba3218d8b337ba5c3ad601bd88179bd9628d01ac53527eda89edc4e unknown_commands=0
2026-12-02 11:38:19 UTC  DONE  all conditions hold
2026-12-02 12:03:05 UTC  DONE  all conditions hold
2026-12-02 12:04:30 UTC  DONE  all conditions hold
```
