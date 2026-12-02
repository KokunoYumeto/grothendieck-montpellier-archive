# How the run worked: Q62_05_62_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_05_62_078

Page: cote 62, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:57 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 09:40:05 UTC  CROP  P01 P01_c01.jpg scan_box=398,40,752,106 size=700x131
2026-12-02 09:40:05 UTC  CROP  P04 P04_c01.jpg scan_box=1099,107,1229,211 size=700x560
2026-12-02 09:40:05 UTC  CROP  P04 P04_c02.jpg scan_box=1388,118,1601,208 size=700x296
2026-12-02 09:40:06 UTC  CROP  P05 P05_c01.jpg scan_box=778,236,894,327 size=700x549
2026-12-02 09:40:06 UTC  CROP  P06 P06_c01.jpg scan_box=313,366,926,472 size=700x121
2026-12-02 09:40:06 UTC  CROP  P07 P07_c01.jpg scan_box=370,690,539,794 size=700x431
2026-12-02 09:40:06 UTC  CROP  P08 P08_c01.jpg scan_box=1319,705,1443,762 size=700x322
2026-12-02 09:40:06 UTC  CROP  P10 P10_c01.jpg scan_box=660,880,909,937 size=700x160
2026-12-02 09:40:07 UTC  CROP  P11 P11_c01.jpg scan_box=1183,863,1444,961 size=700x263
2026-12-02 09:40:07 UTC  CROP  P12 P12_c01.jpg scan_box=1018,1099,1291,1190 size=700x233
2026-12-02 09:40:07 UTC  CROP  P15 P15_c01.jpg scan_box=1119,1180,1320,1266 size=700x300
2026-12-02 09:40:07 UTC  CROP  P16 P16_c01.jpg scan_box=555,1280,1068,1344 size=700x87
2026-12-02 09:40:07 UTC  CROP  P17 P17_c01.jpg scan_box=433,1332,941,1420 size=700x121
2026-12-02 09:40:07 UTC  CROP  P18 P18_c01.jpg scan_box=658,1794,1050,1898 size=700x186
2026-12-02 09:40:08 UTC  CROP  P18 P18_c02.jpg scan_box=509,1880,809,2004 size=700x289
2026-12-02 09:41:30 UTC  READINGS  places=13 letters=24 seen_sha256=b496e4c32bac1cc9d5b101d942452c332dec70a7d2296dc12f64099441731465
2026-12-02 09:43:12 UTC  CROP  X01 X01_c01.jpg scan_box=342,465,686,535 size=700x142 on=G01
2026-12-02 09:43:34 UTC  CROP  P17 P17_c02.jpg scan_box=411,1597,898,1676 size=700x114
2026-12-02 09:44:52 UTC  APPLY  places=13 changed=5 page_sha256=0df9de2c00e142d312f360df029ad327a74dd403d6931fabdac6ac985e06f333 answers_sha256=cbe2dcd5d75635d03188515e789875d48337e10b7a5121c2e2b91b252a440cd4 unknown_commands=0
2026-12-02 09:44:52 UTC  DONE  all conditions hold
2026-12-02 10:04:30 UTC  APPLY  places=13 changed=5 page_sha256=0df9de2c00e142d312f360df029ad327a74dd403d6931fabdac6ac985e06f333 answers_sha256=e80273027960570d3773ac1a323cfa9e805fa52cd43b18ac2034db15991bf6a2 unknown_commands=0
2026-12-02 10:04:31 UTC  DONE  all conditions hold
2026-12-02 10:05:29 UTC  DONE  all conditions hold
2026-12-02 10:07:10 UTC  DONE  all conditions hold
```
