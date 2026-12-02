# How the run worked: Q116_01_116_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_01_116_003

Page: cote 116, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:23 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-02 12:18:25 UTC  CROP  P01 P01_c01.jpg scan_box=162,71,553,268 size=700x353 on=page.jpg
2026-12-02 12:18:25 UTC  CROP  P02 P02_c01.jpg scan_box=709,21,953,275 size=672x700 on=page.jpg
2026-12-02 12:18:26 UTC  CROP  P03 P03_c01.jpg scan_box=404,356,710,492 size=700x311
2026-12-02 12:18:26 UTC  CROP  P04 P04_c01.jpg scan_box=37,371,216,758 size=324x700 on=page.jpg
2026-12-02 12:18:26 UTC  CROP  P05 P05_c01.jpg scan_box=393,522,710,774 size=700x556
2026-12-02 12:18:26 UTC  CROP  P05 P05_c02.jpg scan_box=765,603,1087,818 size=700x467
2026-12-02 12:18:26 UTC  CROP  P06 P06_c01.jpg scan_box=431,862,730,1092 size=700x538
2026-12-02 12:18:26 UTC  CROP  P07 P07_c01.jpg scan_box=828,852,1005,1138 size=433x700
2026-12-02 12:18:27 UTC  CROP  P08 P08_c01.jpg scan_box=248,1167,308,1270 size=408x700
2026-12-02 12:18:27 UTC  CROP  P08 P08_c02.jpg scan_box=359,1168,554,1254 size=700x309
2026-12-02 12:18:27 UTC  CROP  P09 P09_c01.jpg scan_box=680,1191,954,1289 size=700x250
2026-12-02 12:18:27 UTC  CROP  P10 P10_c01.jpg scan_box=989,1200,1176,1266 size=700x247
2026-12-02 12:18:27 UTC  CROP  P11 P11_c01.jpg scan_box=1059,1332,1203,1400 size=700x331
2026-12-02 12:18:28 UTC  CROP  P12 P12_c01.jpg scan_box=559,1468,776,1559 size=700x294
2026-12-02 12:19:46 UTC  READINGS  places=12 letters=24 seen_sha256=0ad06a1530a64071238127ee519903e92dd23c98a1b928ab47acff16ff4d9b8d
2026-12-02 12:21:08 UTC  CROP  P05 P05_c03.jpg scan_box=540,651,701,736 size=700x370
2026-12-02 12:21:08 UTC  CROP  P06 P06_c02.jpg scan_box=550,955,612,1007 size=700x587
2026-12-02 12:23:38 UTC  APPLY  places=12 changed=11 page_sha256=275b16281f761524e1bf9ec716ab4d44e5a30c6fb8a0aa84e35a99bde182dc6e answers_sha256=a483cd86ed74bc36c769e6ca470c5e06ad9945543092d6b13dc25f216c608409 unknown_commands=0
2026-12-02 12:23:38 UTC  DONE  all conditions hold
2026-12-02 12:55:18 UTC  APPLY  places=12 changed=12 page_sha256=e85fe646fbfed2d583e1a829d4c8ace3be1982c2f38186e874d72c71198b1db8 answers_sha256=54d56f398c19726607f67a84ebe0739136609326f4343a9ace40bae1a6997b63 unknown_commands=0
2026-12-02 12:55:18 UTC  DONE  all conditions hold
2026-12-02 13:01:43 UTC  DONE  all conditions hold
```
