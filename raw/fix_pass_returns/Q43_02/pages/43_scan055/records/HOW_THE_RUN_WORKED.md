# How the run worked: Q43_02_43_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_02_43_055

Page: cote 43, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:12 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 09:11:14 UTC  CROP  P03 P03_c01.jpg scan_box=457,247,997,368 size=700x157
2026-12-02 09:11:14 UTC  CROP  P04 P04_c01.jpg scan_box=1040,473,1532,590 size=700x166
2026-12-02 09:11:14 UTC  CROP  P05 P05_c01.jpg scan_box=454,608,1032,759 size=700x183
2026-12-02 09:11:15 UTC  CROP  P06 P06_c01.jpg scan_box=881,730,1045,783 size=700x226
2026-12-02 09:11:15 UTC  CROP  P07 P07_c01.jpg scan_box=969,839,1087,906 size=700x397 on=G03
2026-12-02 09:11:15 UTC  CROP  P08 P08_c01.jpg scan_box=1182,922,1468,1078 size=700x382
2026-12-02 09:11:15 UTC  CROP  P10 P10_c01.jpg scan_box=1230,1078,1324,1144 size=700x491
2026-12-02 09:11:15 UTC  CROP  P12 P12_c01.jpg scan_box=1318,1194,1594,1286 size=700x233
2026-12-02 09:11:15 UTC  CROP  P13 P13_c01.jpg scan_box=1132,1265,1294,1336 size=700x307
2026-12-02 09:11:15 UTC  CROP  P14 P14_c01.jpg scan_box=1419,1480,1536,1562 size=700x491
2026-12-02 09:11:16 UTC  CROP  P15 P15_c01.jpg scan_box=1179,1556,1553,1617 size=700x114
2026-12-02 09:11:16 UTC  CROP  P16 P16_c01.jpg scan_box=103,1182,569,1655 size=690x700 on=page.jpg
2026-12-02 09:11:16 UTC  CROP  P17 P17_c01.jpg scan_box=576,1174,1016,1549 size=700x597 on=page.jpg
2026-12-02 09:11:16 UTC  CROP  P18 P18_c01.jpg scan_box=414,1758,775,1850 size=700x178
2026-12-02 09:13:00 UTC  READINGS  places=14 letters=28 seen_sha256=4871129842c52535bbd2d4f7229c885714e202d523ae9a06e6c077964ae44c22
2026-12-02 09:13:46 UTC  CROP  P05 P05_c02.jpg scan_box=1034,614,1663,752 size=700x154
2026-12-02 09:13:46 UTC  CROP  P06 P06_c02.jpg scan_box=523,709,1271,807 size=700x92
2026-12-02 09:13:46 UTC  CROP  P18 P18_c02.jpg scan_box=658,1650,1570,1733 size=700x64
2026-12-02 09:16:32 UTC  APPLY  places=14 changed=10 page_sha256=f2ffa38af6c3a4272631f22c68c0ec2b992486448c04bccdea22ce6dc6ec0767 answers_sha256=606771641afff8e48768733e860ba38b2f1632f95ff9f4782cc0f7d844a8c503 unknown_commands=0
2026-12-02 09:16:32 UTC  DONE  all conditions hold
2026-12-02 09:43:26 UTC  CROP  X01 X01_c01.jpg scan_box=1250,70,1485,175 size=700x313 on=G01
2026-12-02 09:44:14 UTC  APPLY  places=14 changed=11 page_sha256=b6ec43905b96ebaecb683ded54d6b333459f1f2e4c26e60db08ab5f72c8f1a63 answers_sha256=030260d9e98d591f84d70d1bcd90e04a4238ff26fda838a3a94a7b26e6fd5b8f unknown_commands=0
2026-12-02 09:44:14 UTC  DONE  all conditions hold
2026-12-02 09:47:40 UTC  DONE  all conditions hold
```
