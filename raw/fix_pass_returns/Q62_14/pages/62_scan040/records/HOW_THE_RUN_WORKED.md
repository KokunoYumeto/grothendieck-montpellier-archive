# How the run worked: Q62_14_62_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_14_62_040

Page: cote 62, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:53 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=18
2026-12-02 13:05:10 UTC  CROP  P01 P01_c01.jpg scan_box=588,323,878,463 size=700x338
2026-12-02 13:05:10 UTC  CROP  P01 P01_c02.jpg scan_box=875,327,1423,457 size=700x166
2026-12-02 13:05:11 UTC  CROP  P04 P04_c01.jpg scan_box=583,845,784,951 size=700x369
2026-12-02 13:05:11 UTC  CROP  P05 P05_c01.jpg scan_box=800,774,1301,877 size=700x144
2026-12-02 13:05:11 UTC  CROP  P07 P07_c01.jpg scan_box=661,958,904,1056 size=700x282
2026-12-02 13:05:12 UTC  CROP  P07 P07_c02.jpg scan_box=1207,926,1515,1030 size=700x236
2026-12-02 13:05:12 UTC  CROP  P11 P11_c01.jpg scan_box=474,1305,600,1354 size=700x272
2026-12-02 13:05:13 UTC  CROP  P14 P14_c01.jpg scan_box=360,1402,901,1470 size=700x88
2026-12-02 13:05:13 UTC  CROP  P15 P15_c01.jpg scan_box=607,1472,1084,1551 size=700x116
2026-12-02 13:05:13 UTC  CROP  P16 P16_c01.jpg scan_box=539,1597,695,1662 size=700x292
2026-12-02 13:05:14 UTC  CROP  P17 P17_c01.jpg scan_box=1052,1589,1186,1666 size=700x402
2026-12-02 13:05:14 UTC  CROP  P18 P18_c01.jpg scan_box=347,1670,1216,1765 size=700x77
2026-12-02 13:06:00 UTC  CROP  P18 P18_c02.jpg scan_box=483,1681,786,1761 size=700x185
2026-12-02 13:06:00 UTC  CROP  X01 X01_c01.jpg scan_box=1221,1584,1590,1686 size=700x193 on=G03
2026-12-02 13:06:43 UTC  READINGS  places=11 letters=21 seen_sha256=d11ac96a83fc7af9166ca7cc8db61965f175ed6034024f95e19fc1269f32f755
2026-12-02 13:08:50 UTC  CROP  X02 X02_c01.jpg scan_box=645,639,816,721 size=700x336 on=G01
2026-12-02 13:10:19 UTC  APPLY  places=11 changed=9 page_sha256=9ed59763f73f7f5b5ad77c6421ea9b4553c339be4637adc2bfb007bffed7fd28 answers_sha256=2bcb606335aef69904d5cc629d2e6b5cb73560d6f13e5a08a7186acf692a8f44 unknown_commands=0
2026-12-02 13:10:19 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
