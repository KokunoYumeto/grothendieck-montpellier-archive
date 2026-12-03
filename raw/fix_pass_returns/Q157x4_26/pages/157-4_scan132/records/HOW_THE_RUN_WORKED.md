# How the run worked: Q157x4_26_157-4_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_26_157-4_132

Page: cote 157-4, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:34 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-03 16:06:03 UTC  CROP  P02 P02_c01.jpg scan_box=1093,85,1410,180 size=700x210
2026-12-03 16:06:03 UTC  CROP  P05 P05_c01.jpg scan_box=1150,350,1492,443 size=700x190
2026-12-03 16:06:03 UTC  CROP  P06 P06_c01.jpg scan_box=244,662,302,753 size=446x700
2026-12-03 16:06:04 UTC  CROP  P07 P07_c01.jpg scan_box=299,666,367,737 size=670x700
2026-12-03 16:06:04 UTC  CROP  P08 P08_c01.jpg scan_box=634,645,1075,718 size=700x116
2026-12-03 16:06:04 UTC  CROP  P09 P09_c01.jpg scan_box=1173,603,1402,666 size=700x193
2026-12-03 16:06:04 UTC  CROP  P09 P09_c02.jpg scan_box=1199,686,1255,757 size=552x700
2026-12-03 16:06:04 UTC  CROP  P11 P11_c01.jpg scan_box=913,734,1111,835 size=700x357
2026-12-03 16:06:05 UTC  CROP  P12 P12_c01.jpg scan_box=723,865,889,915 size=700x211
2026-12-03 16:06:05 UTC  CROP  P12 P12_c02.jpg scan_box=896,1008,1067,1206 size=605x700
2026-12-03 16:06:05 UTC  CROP  P14 P14_c01.jpg scan_box=265,1411,519,1490 size=700x218 on=G04
2026-12-03 16:06:05 UTC  CROP  P14 P14_c02.jpg scan_box=882,1359,1316,1434 size=700x121 on=G04
2026-12-03 16:06:06 UTC  CROP  P15 P15_c01.jpg scan_box=560,1411,1230,1504 size=700x97
2026-12-03 16:06:06 UTC  CROP  P16 P16_c01.jpg scan_box=700,1516,830,1593 size=700x415
2026-12-03 16:06:06 UTC  CROP  P17 P17_c01.jpg scan_box=737,1792,991,1879 size=700x240
2026-12-03 16:06:07 UTC  CROP  P17 P17_c02.jpg scan_box=864,1918,1024,2025 size=700x468
2026-12-03 16:06:07 UTC  CROP  X01 X01_c01.jpg scan_box=1106,174,1223,228 size=700x323 on=G01
2026-12-03 16:06:07 UTC  CROP  P10 P10_c01.jpg scan_box=530,768,685,829 size=700x275
2026-12-03 16:08:34 UTC  READINGS  places=12 letters=12 seen_sha256=7902bf1a83242367d73ffc7557dc1450a382f0472ad5fba604e63d90daa3753b
2026-12-03 16:08:55 UTC  CROP  X02 X02_c01.jpg scan_box=555,776,670,823 size=700x286 on=G02
2026-12-03 16:11:08 UTC  APPLY  places=12 changed=13 page_sha256=2c365b560234bfbce4fcc719bd0cfa762650709f4c2c50a5c8d11c52b4d7d21e answers_sha256=d1f9ecb00949dc3ee983c651de8fd62ce416d3507438fe4c092c16a19b8929f2 unknown_commands=0
2026-12-03 16:11:08 UTC  DONE  all conditions hold
2026-12-03 16:22:32 UTC  DONE  all conditions hold
```
