# How the run worked: P79_08_79_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_08_79_161

Page: cote 79, scan 161. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:34 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-02 08:05:33 UTC  CROP  P01 P01_c01.jpg scan_box=442,65,567,123 size=700x325
2026-12-02 08:05:34 UTC  CROP  P03 P03_c01.jpg scan_box=366,227,512,319 size=700x441
2026-12-02 08:05:34 UTC  CROP  P04 P04_c01.jpg scan_box=306,343,790,424 size=700x117
2026-12-02 08:05:34 UTC  CROP  P05 P05_c01.jpg scan_box=751,282,1162,342 size=700x102
2026-12-02 08:05:34 UTC  CROP  P06 P06_c01.jpg scan_box=862,329,1313,425 size=700x149
2026-12-02 08:05:34 UTC  CROP  P07 P07_c01.jpg scan_box=264,537,385,631 size=700x544
2026-12-02 08:05:34 UTC  CROP  P07 P07_c02.jpg scan_box=446,529,798,705 size=700x350
2026-12-02 08:05:35 UTC  CROP  P07 P07_c03.jpg scan_box=887,516,1074,617 size=700x378
2026-12-02 08:05:35 UTC  CROP  P07 P07_c04.jpg scan_box=1428,713,1604,828 size=700x457
2026-12-02 08:05:35 UTC  CROP  P08 P08_c01.jpg scan_box=298,885,823,996 size=700x148
2026-12-02 08:05:35 UTC  CROP  P09 P09_c01.jpg scan_box=412,983,613,1068 size=700x296
2026-12-02 08:05:35 UTC  CROP  P10 P10_c01.jpg scan_box=863,825,1277,909 size=700x142 on=G02
2026-12-02 08:05:36 UTC  CROP  P10 P10_c02.jpg scan_box=1237,829,1646,906 size=700x132 on=G02
2026-12-02 08:05:36 UTC  CROP  P11 P11_c01.jpg scan_box=296,1076,696,1250 size=700x304
2026-12-02 08:05:36 UTC  CROP  P12 P12_c01.jpg scan_box=678,1091,885,1166 size=700x254
2026-12-02 08:05:36 UTC  CROP  P15 P15_c01.jpg scan_box=1425,1146,1614,1219 size=700x270
2026-12-02 08:05:36 UTC  CROP  P19 P19_c01.jpg scan_box=876,1368,1439,1539 size=700x213
2026-12-02 08:05:36 UTC  CROP  P20 P20_c01.jpg scan_box=277,1683,500,1799 size=700x364
2026-12-02 08:05:37 UTC  CROP  P21 P21_c01.jpg scan_box=1331,1706,1635,1799 size=700x214
2026-12-02 08:05:37 UTC  CROP  P22 P22_c01.jpg scan_box=265,2189,392,2267 size=700x430
2026-12-02 08:06:56 UTC  READINGS  places=17 letters=34 seen_sha256=063364cebe4336bdb7fb9cf00f5d1ef645d3b6b0e27b4aef89b5903b40ac06ca
2026-12-02 08:10:54 UTC  APPLY  places=17 changed=11 page_sha256=84c5d35c0d55b055db8ac2cbd6a2bccc58cffaa16d8c629064d01f877ede97b8 answers_sha256=9fe08b097f6a9397bf8b3c0638ed9f51a23faac457685423e2af0c1d08f00c15 unknown_commands=0
2026-12-02 08:10:54 UTC  DONE  all conditions hold
2026-12-02 08:32:21 UTC  DONE  all conditions hold
```
