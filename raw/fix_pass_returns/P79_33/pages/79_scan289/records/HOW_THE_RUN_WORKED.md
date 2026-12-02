# How the run worked: P79_33_79_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_33_79_289

Page: cote 79, scan 289. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:55 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=6
2026-12-02 08:05:42 UTC  CROP  P01 P01_c01.jpg scan_box=513,96,777,281 size=700x491
2026-12-02 08:05:42 UTC  CROP  P01 P01_c02.jpg scan_box=1018,37,1356,257 size=700x456 on=page.jpg
2026-12-02 08:05:42 UTC  CROP  P05 P05_c01.jpg scan_box=340,449,423,539 size=646x700
2026-12-02 08:05:42 UTC  CROP  P05 P05_c02.jpg scan_box=725,435,902,547 size=700x443
2026-12-02 08:05:42 UTC  CROP  P05 P05_c03.jpg scan_box=881,538,1071,648 size=700x405
2026-12-02 08:05:42 UTC  CROP  P06 P06_c01.jpg scan_box=1168,636,1294,718 size=700x456 on=G02
2026-12-02 08:05:43 UTC  CROP  P07 P07_c01.jpg scan_box=807,736,1004,849 size=700x402 on=G02
2026-12-02 08:05:43 UTC  CROP  P08 P08_c01.jpg scan_box=194,891,297,1018 size=568x700 on=page.jpg
2026-12-02 08:05:43 UTC  CROP  P09 P09_c01.jpg scan_box=950,836,1157,925 size=700x301
2026-12-02 08:05:43 UTC  CROP  P10 P10_c01.jpg scan_box=905,906,1140,1046 size=700x417
2026-12-02 08:05:43 UTC  CROP  P10 P10_c02.jpg scan_box=1200,903,1444,1010 size=700x307
2026-12-02 08:05:43 UTC  CROP  P11 P11_c01.jpg scan_box=1143,1025,1318,1094 size=700x276
2026-12-02 08:05:43 UTC  CROP  P12 P12_c01.jpg scan_box=11,1109,117,1204 size=700x627 on=page.jpg
2026-12-02 08:06:53 UTC  READINGS  places=9 letters=18 seen_sha256=7210e911568b3ee89b631b250fa1e7af9367597b8586215126905c4b412de3a3
2026-12-02 08:07:56 UTC  CROP  P07 P07_c02.jpg scan_box=697,762,756,827 size=635x700 on=G02
2026-12-02 08:08:46 UTC  APPLY  places=9 changed=4 page_sha256=f617e7f230b00674cdf4bb60eb48fb8e80da5839c1bbb18e7ebd58edd2bb2459 answers_sha256=9b668cd9a528bb066d6cd1281784da961222ebd265c39f74b6caf15b5a54c5a3 unknown_commands=0
2026-12-02 08:08:46 UTC  DONE  all conditions hold
2026-12-02 08:16:49 UTC  DONE  all conditions hold
2026-12-02 08:18:00 UTC  DONE  all conditions hold
```
