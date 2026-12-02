# How the run worked: Q94_02_94_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_02_94_009

Page: cote 94, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:42 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=36
2026-12-02 12:21:41 UTC  CROP  P01 P01_c01.jpg scan_box=863,42,988,126 size=700x470
2026-12-02 12:21:41 UTC  CROP  P02 P02_c01.jpg scan_box=1162,87,1310,145 size=700x274
2026-12-02 12:21:41 UTC  CROP  P04 P04_c01.jpg scan_box=923,101,1077,159 size=700x264
2026-12-02 12:21:41 UTC  CROP  P05 P05_c01.jpg scan_box=766,205,1048,310 size=700x261
2026-12-02 12:21:41 UTC  CROP  P07 P07_c01.jpg scan_box=1200,168,1409,254 size=700x288
2026-12-02 12:21:42 UTC  CROP  P12 P12_c01.jpg scan_box=1348,393,1438,446 size=700x412
2026-12-02 12:21:42 UTC  CROP  P13 P13_c01.jpg scan_box=1468,380,1560,450 size=700x533
2026-12-02 12:21:42 UTC  CROP  P15 P15_c01.jpg scan_box=536,552,792,653 size=700x276
2026-12-02 12:21:42 UTC  CROP  P15 P15_c02.jpg scan_box=785,569,1223,651 size=700x131
2026-12-02 12:21:42 UTC  CROP  P16 P16_c01.jpg scan_box=1022,757,1346,827 size=700x151
2026-12-02 12:21:42 UTC  CROP  P18 P18_c01.jpg scan_box=1175,968,1404,1029 size=700x186
2026-12-02 12:21:43 UTC  CROP  P19 P19_c01.jpg scan_box=670,1064,863,1172 size=700x392
2026-12-02 12:21:43 UTC  CROP  P22 P22_c01.jpg scan_box=1184,1247,1463,1353 size=700x266
2026-12-02 12:21:43 UTC  CROP  P24 P24_c01.jpg scan_box=386,1380,481,1438 size=700x427
2026-12-02 12:21:43 UTC  CROP  P26 P26_c01.jpg scan_box=989,1345,1193,1414 size=700x237
2026-12-02 12:21:43 UTC  CROP  P27 P27_c01.jpg scan_box=1165,1453,1532,1532 size=700x151
2026-12-02 12:21:44 UTC  CROP  P31 P31_c01.jpg scan_box=275,1856,507,1939 size=700x250
2026-12-02 12:21:44 UTC  CROP  P32 P32_c01.jpg scan_box=496,1838,647,1934 size=700x445
2026-12-02 12:21:44 UTC  CROP  P33 P33_c01.jpg scan_box=1018,1879,1212,1964 size=700x307
2026-12-02 12:21:44 UTC  CROP  P34 P34_c01.jpg scan_box=810,1973,1095,2059 size=700x211
2026-12-02 12:22:47 UTC  READINGS  places=19 letters=36 seen_sha256=5216a671460c227da092c6ba2f3704dec83dca2a90ade4133c8915e599d8e3e1
2026-12-02 12:25:53 UTC  APPLY  places=19 changed=6 page_sha256=ce235043f8b173343118e51dc30495be3e1d4b6585daf123a0ca90b54570168b answers_sha256=7ec2624dc379b9d63925b79ef684c306386b63302e75e743f8c6d74f9175481e unknown_commands=0
2026-12-02 12:25:53 UTC  DONE  all conditions hold
2026-12-02 12:45:33 UTC  APPLY  places=19 changed=6 page_sha256=ce235043f8b173343118e51dc30495be3e1d4b6585daf123a0ca90b54570168b answers_sha256=9fec1420db502e65185d9e17cc90d4bc79b6050e8c86b6e67c0b7c54c4b2aa16 unknown_commands=0
2026-12-02 12:45:33 UTC  DONE  all conditions hold
2026-12-02 12:58:20 UTC  DONE  all conditions hold
```
