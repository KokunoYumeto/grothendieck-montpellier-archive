# How the run worked: Q27_06_27_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_06_27_033

Page: cote 27, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:19 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=26
2026-12-02 08:41:23 UTC  CROP  P03 P03_c01.jpg scan_box=780,170,1112,278 size=700x228
2026-12-02 08:41:23 UTC  CROP  P10 P10_c01.jpg scan_box=760,858,896,917 size=700x304
2026-12-02 08:41:23 UTC  CROP  P11 P11_c01.jpg scan_box=927,858,1197,923 size=700x169
2026-12-02 08:41:23 UTC  CROP  P14 P14_c01.jpg scan_box=1228,946,1581,1014 size=700x135
2026-12-02 08:41:23 UTC  CROP  P16 P16_c01.jpg scan_box=763,1039,871,1124 size=700x551
2026-12-02 08:41:23 UTC  CROP  P22 P22_c01.jpg scan_box=1125,1468,1571,1541 size=700x115 on=G04
2026-12-02 08:41:23 UTC  CROP  P24 P24_c01.jpg scan_box=375,1592,921,1659 size=700x86
2026-12-02 08:41:24 UTC  CROP  P25 P25_c01.jpg scan_box=375,1658,931,1741 size=700x104
2026-12-02 08:41:24 UTC  CROP  P26 P26_c01.jpg scan_box=1316,1709,1668,1820 size=700x221
2026-12-02 08:42:13 UTC  CROP  P26 P26_c02.jpg scan_box=397,1768,1050,1872 size=700x111
2026-12-02 08:43:17 UTC  READINGS  places=10 letters=19 seen_sha256=b095186c914deca9d59fad71273c939df73d4fe30c4507eebf329d8e50eba022
2026-12-02 08:46:06 UTC  APPLY  places=10 changed=2 page_sha256=d8f52f00d5b938d3064b6dab351377963d5598069d871f6833fd620aa6331d84 answers_sha256=3156cc2a8c5de11c36832db88c2a46a7be57168546d3e9e4bdf92bd3d63d0a39 unknown_commands=0
2026-12-02 08:46:06 UTC  DONE  all conditions hold
2026-12-02 09:24:35 UTC  DONE  all conditions hold
```
