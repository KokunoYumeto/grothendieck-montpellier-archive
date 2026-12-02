# How the run worked: Q121_03_121_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_03_121_033

Page: cote 121, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:14 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=19
2026-12-02 13:05:13 UTC  CROP  P01 P01_c01.jpg scan_box=725,18,1054,106 size=700x187
2026-12-02 13:05:14 UTC  CROP  P02 P02_c01.jpg scan_box=728,92,1012,174 size=700x202
2026-12-02 13:05:14 UTC  CROP  P03 P03_c01.jpg scan_box=493,268,554,322 size=700x620
2026-12-02 13:05:15 UTC  CROP  P04 P04_c01.jpg scan_box=756,268,1094,333 size=700x135
2026-12-02 13:05:15 UTC  CROP  P05 P05_c01.jpg scan_box=650,572,1128,657 size=700x124
2026-12-02 13:05:16 UTC  CROP  P09 P09_c01.jpg scan_box=1288,965,1459,1052 size=700x356
2026-12-02 13:05:16 UTC  CROP  P10 P10_c01.jpg scan_box=843,1216,1087,1306 size=700x258
2026-12-02 13:05:16 UTC  CROP  P11 P11_c01.jpg scan_box=1411,1438,1554,1504 size=700x323
2026-12-02 13:05:17 UTC  CROP  P15 P15_c01.jpg scan_box=1182,1698,1572,1800 size=700x183
2026-12-02 13:05:17 UTC  CROP  P17 P17_c01.jpg scan_box=1290,1969,1524,2053 size=700x251
2026-12-02 13:06:52 UTC  CROP  P11 P11_c02.jpg scan_box=287,1509,799,1586 size=700x105
2026-12-02 13:06:52 UTC  CROP  P15 P15_c02.jpg scan_box=300,1816,759,1939 size=700x188
2026-12-02 13:06:52 UTC  CROP  P08 P08_c01.jpg scan_box=987,898,1113,972 size=700x411 on=G04
2026-12-02 13:07:49 UTC  READINGS  places=10 letters=20 seen_sha256=c2ede8f7830bd9e757722a46baaf2e90be18247c5203c9da9874d4e0444c3843
2026-12-02 13:11:28 UTC  CROP  X01 X01_c01.jpg scan_box=549,1556,743,1643 size=700x314 on=G06
2026-12-02 13:13:18 UTC  APPLY  places=10 changed=6 page_sha256=f0a64e01a7f217edd6594acc4086fd062bb11b9ccd98061ce048076d92d47046 answers_sha256=22f6823de435901d76ae605a0629caf77dc6d4652ad67688139a6a965b42f994 unknown_commands=0
2026-12-02 13:13:18 UTC  DONE  all conditions hold
2026-12-02 13:25:04 UTC  DONE  all conditions hold
2026-12-02 13:25:52 UTC  DONE  all conditions hold
```
