# How the run worked: Q21_04_21_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_04_21_024

Page: cote 21, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:03 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=37
2026-12-02 09:22:22 UTC  CROP  P03 P03_c01.jpg scan_box=773,295,986,369 size=700x243
2026-12-02 09:22:22 UTC  CROP  P05 P05_c01.jpg scan_box=1287,396,1521,494 size=700x293
2026-12-02 09:22:22 UTC  CROP  P08 P08_c01.jpg scan_box=653,633,845,741 size=700x394
2026-12-02 09:22:22 UTC  CROP  P08 P08_c02.jpg scan_box=908,624,1377,750 size=700x188
2026-12-02 09:22:22 UTC  CROP  P09 P09_c01.jpg scan_box=719,859,979,961 size=700x275
2026-12-02 09:22:22 UTC  CROP  P11 P11_c01.jpg scan_box=1123,962,1615,1074 size=700x159
2026-12-02 09:22:23 UTC  CROP  P12 P12_c01.jpg scan_box=479,1092,624,1177 size=700x410
2026-12-02 09:22:23 UTC  CROP  P13 P13_c01.jpg scan_box=657,1205,838,1280 size=700x290
2026-12-02 09:22:23 UTC  CROP  P14 P14_c01.jpg scan_box=1358,1196,1582,1290 size=700x294
2026-12-02 09:22:23 UTC  CROP  P15 P15_c01.jpg scan_box=563,1303,776,1390 size=700x286
2026-12-02 09:22:23 UTC  CROP  P16 P16_c01.jpg scan_box=972,1247,1465,1381 size=700x190
2026-12-02 09:22:23 UTC  CROP  P18 P18_c01.jpg scan_box=700,1427,1034,1533 size=700x222
2026-12-02 09:22:24 UTC  CROP  P18 P18_c02.jpg scan_box=1033,1435,1137,1520 size=700x572
2026-12-02 09:22:24 UTC  CROP  P18 P18_c03.jpg scan_box=1133,1424,1537,1552 size=700x222
2026-12-02 09:22:24 UTC  CROP  P19 P19_c01.jpg scan_box=344,1554,521,1641 size=700x344
2026-12-02 09:22:24 UTC  CROP  P22 P22_c01.jpg scan_box=384,1698,1315,1796 size=700x74
2026-12-02 09:22:24 UTC  CROP  P31 P31_c01.jpg scan_box=861,1945,1050,2051 size=700x393
2026-12-02 09:22:24 UTC  CROP  P32 P32_c01.jpg scan_box=1034,1970,1193,2056 size=700x379
2026-12-02 09:22:24 UTC  CROP  P33 P33_c01.jpg scan_box=1144,1947,1247,1995 size=700x326
2026-12-02 09:22:25 UTC  CROP  P34 P34_c01.jpg scan_box=1346,1971,1652,2058 size=700x199
2026-12-02 09:22:25 UTC  CROP  P35 P35_c01.jpg scan_box=505,2051,672,2137 size=700x360
2026-12-02 09:22:25 UTC  CROP  P38 P38_c01.jpg scan_box=34,1381,430,1853 size=587x700
2026-12-02 09:24:03 UTC  CROP  P38 P38_c02.jpg scan_box=214,1465,553,1738 size=700x564
2026-12-02 09:24:04 UTC  CROP  P22 P22_c02.jpg scan_box=386,1687,814,1796 size=700x178
2026-12-02 09:24:04 UTC  CROP  P22 P22_c03.jpg scan_box=802,1691,1303,1792 size=700x141
2026-12-02 09:25:22 UTC  READINGS  places=23 letters=45 seen_sha256=741e552e96b82b753873bcf6a6cd83ce57bda60c12a739bf27f0d91f3ff04b06
2026-12-02 09:29:33 UTC  APPLY  places=23 changed=8 page_sha256=81ea55f3beca3ca823774de057556af103db48142fbab1695e0bf4b8e2c0db8f answers_sha256=59d8c628e3ce88f3e3a057eac293cc003c491fbfaaa02127209ff95953836c4e unknown_commands=0
2026-12-02 09:29:33 UTC  DONE  all conditions hold
2026-12-02 09:45:30 UTC  APPLY  places=23 changed=8 page_sha256=81ea55f3beca3ca823774de057556af103db48142fbab1695e0bf4b8e2c0db8f answers_sha256=da6d2aa6bab257ddad6e62d1af8fae4767dc625fd2ef03698086c2cae7647377 unknown_commands=0
2026-12-02 09:45:30 UTC  DONE  all conditions hold
2026-12-02 09:46:15 UTC  DONE  all conditions hold
```
