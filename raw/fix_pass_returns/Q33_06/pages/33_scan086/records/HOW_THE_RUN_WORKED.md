# How the run worked: Q33_06_33_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_06_33_086

Page: cote 33, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 10:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:28:06 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=24
2026-12-02 09:29:43 UTC  CROP  P01 P01_c01.jpg scan_box=187,59,320,153 size=700x495
2026-12-02 09:29:43 UTC  CROP  P02 P02_c01.jpg scan_box=388,39,845,147 size=700x165
2026-12-02 09:29:44 UTC  CROP  P03 P03_c01.jpg scan_box=947,122,1228,248 size=700x314
2026-12-02 09:29:44 UTC  CROP  P03 P03_c02.jpg scan_box=1266,121,1535,242 size=700x315
2026-12-02 09:29:44 UTC  CROP  P03 P03_c03.jpg scan_box=816,222,1115,301 size=700x185
2026-12-02 09:29:44 UTC  CROP  P03 P03_c04.jpg scan_box=1106,231,1622,321 size=700x122
2026-12-02 09:29:44 UTC  CROP  P06 P06_c01.jpg scan_box=981,366,1586,461 size=700x110
2026-12-02 09:29:44 UTC  CROP  P06 P06_c02.jpg scan_box=236,471,511,597 size=700x321
2026-12-02 09:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=136,590,209,697 size=478x700
2026-12-02 09:29:45 UTC  CROP  P08 P08_c01.jpg scan_box=47,721,344,918 size=700x464
2026-12-02 09:29:45 UTC  CROP  P08 P08_c02.jpg scan_box=328,721,698,904 size=700x346
2026-12-02 09:29:45 UTC  CROP  P08 P08_c03.jpg scan_box=803,640,985,882 size=526x700
2026-12-02 09:29:45 UTC  CROP  P08 P08_c04.jpg scan_box=966,675,1499,853 size=700x234
2026-12-02 09:29:45 UTC  CROP  P11 P11_c01.jpg scan_box=1402,991,1510,1077 size=700x557
2026-12-02 09:29:45 UTC  CROP  P12 P12_c01.jpg scan_box=596,1121,946,1226 size=700x210
2026-12-02 09:29:46 UTC  CROP  P15 P15_c01.jpg scan_box=169,1381,443,1653 size=700x695
2026-12-02 09:29:46 UTC  CROP  P16 P16_c01.jpg scan_box=1099,1644,1329,1733 size=700x271
2026-12-02 09:29:46 UTC  CROP  P17 P17_c01.jpg scan_box=221,1857,291,1943 size=570x700
2026-12-02 09:29:46 UTC  CROP  P18 P18_c01.jpg scan_box=1351,1808,1547,1882 size=700x264
2026-12-02 09:29:46 UTC  CROP  P19 P19_c01.jpg scan_box=332,1935,743,2039 size=700x177
2026-12-02 09:29:46 UTC  CROP  P20 P20_c01.jpg scan_box=1468,1913,1607,1997 size=700x423
2026-12-02 09:29:46 UTC  CROP  P21 P21_c01.jpg scan_box=383,2018,455,2089 size=700x690
2026-12-02 09:29:47 UTC  CROP  P26 P26_c01.jpg scan_box=19,1903,231,2130 size=654x700
2026-12-02 09:30:52 UTC  CROP  P22 P22_c01.jpg scan_box=1114,1998,1232,2068 size=700x415
2026-12-02 09:30:52 UTC  CROP  P24 P24_c01.jpg scan_box=1437,1998,1663,2129 size=700x406 on=page.jpg
2026-12-02 09:32:05 UTC  CROP  X01 X01_c01.jpg scan_box=1413,1994,1523,2105 size=694x700 on=G05
2026-12-02 09:32:05 UTC  READINGS  places=20 letters=39 seen_sha256=cc32887ad1923732cabed3021207a2150160d5a8ba39eb88572370b9873ab3a3
2026-12-02 09:35:15 UTC  APPLY  places=20 changed=13 page_sha256=2ba5e5d093f6a46ae51acaece0e13b011e5a20f36e46298133d22d95a5dfb450 answers_sha256=b7bfab358b69949d75d19b2646b8e0a063cf2c619fbcf73a54bba92b810dfdb6 unknown_commands=0
2026-12-02 09:35:15 UTC  DONE  all conditions hold
2026-12-02 09:57:55 UTC  READINGS  places=20 letters=39 seen_sha256=5de86208f6acc0d0d647efc0d6bf5f075838e8e3ac04e4b22f6a4753c5fcb31a
2026-12-02 09:57:55 UTC  APPLY  places=20 changed=13 page_sha256=2ba5e5d093f6a46ae51acaece0e13b011e5a20f36e46298133d22d95a5dfb450 answers_sha256=b7bfab358b69949d75d19b2646b8e0a063cf2c619fbcf73a54bba92b810dfdb6 unknown_commands=0
2026-12-02 09:57:55 UTC  DONE  all conditions hold
2026-12-02 10:06:40 UTC  DONE  all conditions hold
```
