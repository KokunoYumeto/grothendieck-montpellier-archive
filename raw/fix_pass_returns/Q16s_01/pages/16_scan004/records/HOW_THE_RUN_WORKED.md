# How the run worked: Q16s_01_16_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_01_16_004

Page: cote 16, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:22 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=28
2026-12-02 15:42:02 UTC  CROP  P02 P02_c01.jpg scan_box=940,90,1170,160 size=700x213
2026-12-02 15:42:02 UTC  CROP  P03 P03_c01.jpg scan_box=698,306,831,378 size=700x379
2026-12-02 15:42:02 UTC  CROP  P05 P05_c01.jpg scan_box=1002,426,1187,508 size=700x310
2026-12-02 15:42:03 UTC  CROP  P07 P07_c01.jpg scan_box=640,672,970,782 size=700x233
2026-12-02 15:42:03 UTC  CROP  P10 P10_c01.jpg scan_box=557,827,742,899 size=700x272
2026-12-02 15:42:03 UTC  CROP  P11 P11_c01.jpg scan_box=538,901,877,986 size=700x176
2026-12-02 15:42:03 UTC  CROP  P12 P12_c01.jpg scan_box=1003,867,1673,961 size=700x98
2026-12-02 15:42:03 UTC  CROP  P13 P13_c01.jpg scan_box=455,1017,915,1123 size=700x161
2026-12-02 15:42:03 UTC  CROP  P14 P14_c01.jpg scan_box=245,1097,483,1200 size=700x303
2026-12-02 15:42:04 UTC  CROP  P15 P15_c01.jpg scan_box=622,1051,1075,1211 size=700x247 on=G04
2026-12-02 15:42:04 UTC  CROP  P18 P18_c01.jpg scan_box=792,1542,1172,1635 size=700x171
2026-12-02 15:42:04 UTC  CROP  X01 X01_c01.jpg scan_box=638,1645,830,1741 size=700x350 on=G05
2026-12-02 15:42:04 UTC  CROP  P20 P20_c01.jpg scan_box=235,1794,729,1869 size=700x106
2026-12-02 15:42:04 UTC  CROP  P27 P27_c01.jpg scan_box=242,2066,514,2134 size=700x175
2026-12-02 15:42:04 UTC  CROP  P28 P28_c01.jpg scan_box=720,2061,984,2127 size=700x175
2026-12-02 15:42:05 UTC  CROP  P29 P29_c01.jpg scan_box=1101,1591,1652,1749 size=700x201 on=G06
2026-12-02 15:42:05 UTC  CROP  P30 P30_c01.jpg scan_box=37,490,236,636 size=700x514
2026-12-02 15:42:05 UTC  CROP  P31 P31_c01.jpg scan_box=478,88,808,153 size=700x138 on=page.jpg
2026-12-02 15:44:02 UTC  READINGS  places=17 letters=19 seen_sha256=26271a7d8226eada75e3a64febaf4462580cd8a09338328976153d5cc638beba
2026-12-02 15:44:26 UTC  CROP  P03 P03_c02.jpg scan_box=341,248,393,310 size=587x700
2026-12-02 15:44:27 UTC  CROP  P30 P30_c02.jpg scan_box=22,459,383,700 size=700x467 on=page.jpg
2026-12-02 15:44:27 UTC  CROP  P31 P31_c02.jpg scan_box=1101,1591,1652,1749 size=700x201 on=G06
2026-12-02 15:46:55 UTC  APPLY  places=17 changed=4 page_sha256=809af4d05c2ac4bfabc6f98bf0593fd941b124bd1e739e06519efbb5f6b7767c answers_sha256=90b1c6d2059453f81fc4b65323496c190ec778139b8e1fcf0599fc5f3ebe7347 unknown_commands=0
2026-12-02 15:46:55 UTC  DONE  all conditions hold
```
