# How the run worked: Q135_07_135_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_07_135_043

Page: cote 135, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:18 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=40
2026-12-02 11:47:20 UTC  CROP  P07 P07_c01.jpg scan_box=682,405,776,468 size=700x469
2026-12-02 11:47:20 UTC  CROP  P07 P07_c02.jpg scan_box=785,404,915,470 size=700x355
2026-12-02 11:47:20 UTC  CROP  P08 P08_c01.jpg scan_box=333,461,455,518 size=700x327
2026-12-02 11:47:21 UTC  CROP  P18 P18_c01.jpg scan_box=1040,1119,1104,1170 size=700x558
2026-12-02 11:47:21 UTC  CROP  P19 P19_c01.jpg scan_box=1276,1109,1461,1169 size=700x227
2026-12-02 11:47:21 UTC  CROP  P22 P22_c01.jpg scan_box=943,1262,1010,1327 size=700x679
2026-12-02 11:47:21 UTC  CROP  P24 P24_c01.jpg scan_box=1178,1263,1247,1335 size=671x700
2026-12-02 11:47:21 UTC  CROP  P34 P34_c01.jpg scan_box=908,1936,1004,2003 size=700x489
2026-12-02 11:47:22 UTC  CROP  P35 P35_c01.jpg scan_box=1094,1936,1256,2009 size=700x315
2026-12-02 11:47:22 UTC  CROP  P01 P01_c01.jpg scan_box=1480,184,1535,227 size=700x547
2026-12-02 11:47:22 UTC  CROP  P03 P03_c01.jpg scan_box=1253,248,1475,301 size=700x167
2026-12-02 11:47:22 UTC  CROP  P04 P04_c01.jpg scan_box=1582,254,1683,300 size=700x319
2026-12-02 11:47:22 UTC  CROP  P06 P06_c01.jpg scan_box=676,337,988,405 size=700x153
2026-12-02 11:47:22 UTC  CROP  P21 P21_c01.jpg scan_box=1134,1220,1183,1279 size=581x700
2026-12-02 11:47:22 UTC  CROP  P26 P26_c01.jpg scan_box=1219,1426,1516,1486 size=700x141
2026-12-02 11:47:23 UTC  CROP  P27 P27_c01.jpg scan_box=489,1484,593,1528 size=700x296
2026-12-02 11:47:23 UTC  CROP  P28 P28_c01.jpg scan_box=884,1487,1375,1537 size=700x71
2026-12-02 11:47:23 UTC  CROP  P29 P29_c01.jpg scan_box=954,1547,1181,1591 size=700x136
2026-12-02 11:47:23 UTC  CROP  P31 P31_c01.jpg scan_box=247,1714,304,1760 size=700x565
2026-12-02 11:47:23 UTC  CROP  P33 P33_c01.jpg scan_box=603,1790,675,1831 size=700x399
2026-12-02 11:47:23 UTC  CROP  P36 P36_c01.jpg scan_box=1272,1952,1352,2001 size=700x429
2026-12-02 11:47:24 UTC  CROP  P39 P39_c01.jpg scan_box=364,2148,428,2203 size=700x602
2026-12-02 11:49:06 UTC  READINGS  places=24 letters=48 seen_sha256=9c8f4e3cfba14e4176862420184871e84117470a76ed1b6c01ebff845aacea48
2026-12-02 11:53:26 UTC  APPLY  places=24 changed=10 page_sha256=c38bd362e133d6ff142f280c0d203e77c267848486bcab9d4956823d163b42a6 answers_sha256=851e0ea62cd0ce07f9d8fb034954b3ee326b0b64f4e548763a079480fdc84226 unknown_commands=0
2026-12-02 11:53:27 UTC  DONE  all conditions hold
2026-12-02 12:14:18 UTC  DONE  all conditions hold
2026-12-02 12:15:20 UTC  DONE  all conditions hold
```
