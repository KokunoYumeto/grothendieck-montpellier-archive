# How the run worked: Q157x5_45_157-5_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_45_157-5_226

Page: cote 157-5, scan 226. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:13 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=34
2026-12-03 15:27:17 UTC  CROP  P01 P01_c01.jpg scan_box=201,153,380,246 size=700x364
2026-12-03 15:27:18 UTC  CROP  P06 P06_c01.jpg scan_box=1409,344,1535,426 size=700x456
2026-12-03 15:27:18 UTC  CROP  P08 P08_c01.jpg scan_box=863,462,999,566 size=700x535
2026-12-03 15:27:18 UTC  CROP  P11 P11_c01.jpg scan_box=414,778,506,881 size=625x700
2026-12-03 15:27:18 UTC  CROP  P12 P12_c01.jpg scan_box=661,740,1073,852 size=700x190
2026-12-03 15:27:19 UTC  CROP  P13 P13_c01.jpg scan_box=1058,707,1205,802 size=700x452
2026-12-03 15:27:19 UTC  CROP  P15 P15_c01.jpg scan_box=1041,853,1186,920 size=700x323
2026-12-03 15:27:19 UTC  CROP  P18 P18_c01.jpg scan_box=630,1149,880,1260 size=700x311
2026-12-03 15:27:19 UTC  CROP  P23 P23_c01.jpg scan_box=360,1530,497,1643 size=700x577 on=G03
2026-12-03 15:27:20 UTC  CROP  P25 P25_c01.jpg scan_box=1197,1592,1303,1699 size=693x700
2026-12-03 15:27:20 UTC  CROP  P26 P26_c01.jpg scan_box=1343,1600,1563,1701 size=700x321
2026-12-03 15:27:20 UTC  CROP  P29 P29_c01.jpg scan_box=280,1983,443,2085 size=700x438
2026-12-03 15:27:21 UTC  CROP  P32 P32_c01.jpg scan_box=295,2209,402,2282 size=700x478
2026-12-03 15:27:21 UTC  CROP  P34 P34_c01.jpg scan_box=1377,2112,1670,2224 size=700x268
2026-12-03 15:27:21 UTC  CROP  P35 P35_c01.jpg scan_box=0,1221,439,1873 size=471x700 on=page.jpg
2026-12-03 15:29:01 UTC  CROP  P08 P08_c02.jpg scan_box=797,421,1090,565 size=700x344
2026-12-03 15:29:02 UTC  CROP  X01 X01_c01.jpg scan_box=782,949,885,1053 size=693x700 on=G02
2026-12-03 15:29:38 UTC  READINGS  places=15 letters=15 seen_sha256=048c8fb3f9dc86f42f8930d957f1510c8f56dece68b82018aa29f6ba0e85f9f5
2026-12-03 15:32:25 UTC  APPLY  places=15 changed=10 page_sha256=0c6d7a038c307ad40f6f8c6a384c9664c1d490c03ce425a42cbcb5edf42b5cb4 answers_sha256=11cd2e9d6874fb7c9869bbf38a4158b113dcc25ceea39aafdd7bc486146f1e54 unknown_commands=0
2026-12-03 15:32:25 UTC  DONE  all conditions hold
```
