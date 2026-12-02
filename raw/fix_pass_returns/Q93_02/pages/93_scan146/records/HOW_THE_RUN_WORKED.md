# How the run worked: Q93_02_93_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_02_93_146

Page: cote 93, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:57 UTC.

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
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:11 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-02 08:58:29 UTC  CROP  P03 P03_c01.jpg scan_box=1153,339,1211,431 size=441x700
2026-12-02 08:58:30 UTC  CROP  P05 P05_c01.jpg scan_box=1347,407,1655,477 size=700x159
2026-12-02 08:58:30 UTC  CROP  P06 P06_c01.jpg scan_box=763,520,1085,600 size=700x174
2026-12-02 08:58:30 UTC  CROP  P08 P08_c01.jpg scan_box=527,885,627,990 size=667x700
2026-12-02 08:58:30 UTC  CROP  P08 P08_c02.jpg scan_box=835,863,1198,979 size=700x224
2026-12-02 08:58:30 UTC  CROP  P09 P09_c01.jpg scan_box=561,1083,902,1218 size=700x277
2026-12-02 08:58:30 UTC  CROP  P09 P09_c02.jpg scan_box=911,1070,1249,1186 size=700x240
2026-12-02 08:58:31 UTC  CROP  P09 P09_c03.jpg scan_box=1441,1084,1625,1170 size=700x327
2026-12-02 08:58:31 UTC  CROP  P10 P10_c01.jpg scan_box=485,1161,574,1249 size=700x692
2026-12-02 08:58:31 UTC  CROP  P14 P14_c01.jpg scan_box=1437,1237,1582,1316 size=700x381
2026-12-02 08:58:31 UTC  CROP  P16 P16_c01.jpg scan_box=498,1383,681,1473 size=700x344
2026-12-02 08:58:31 UTC  CROP  P17 P17_c01.jpg scan_box=286,1483,630,1583 size=700x203
2026-12-02 08:58:31 UTC  CROP  P19 P19_c01.jpg scan_box=506,1643,693,1730 size=700x326
2026-12-02 08:58:32 UTC  CROP  P21 P21_c01.jpg scan_box=1321,1741,1595,1820 size=700x202 on=G04
2026-12-02 08:58:32 UTC  CROP  P22 P22_c01.jpg scan_box=448,1928,542,2000 size=700x536
2026-12-02 08:58:32 UTC  CROP  P23 P23_c01.jpg scan_box=1365,1864,1590,1952 size=700x274
2026-12-02 08:58:32 UTC  CROP  P24 P24_c01.jpg scan_box=579,1995,960,2088 size=700x171
2026-12-02 08:59:49 UTC  READINGS  places=15 letters=30 seen_sha256=1b19b288ccbded3f5a3866f5905b980513107adbfbc41589c7dfa92e8104000e
2026-12-02 09:03:29 UTC  APPLY  places=15 changed=3 page_sha256=512285d6375f873dcac87052e0076ad6667da168081df6d708fa17df51729a3f answers_sha256=ba2cf5b99aa58ac65ce5a0263f99addf05c894433253dbc6e17891be40340d15 unknown_commands=0
2026-12-02 09:03:29 UTC  DONE  all conditions hold
2026-12-02 09:04:57 UTC  DONE  all conditions hold
```
