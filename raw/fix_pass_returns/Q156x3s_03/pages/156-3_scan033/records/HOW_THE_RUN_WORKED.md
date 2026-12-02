# How the run worked: Q156x3s_03_156-3_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_03_156-3_033

Page: cote 156-3, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P08 (none (G02 x0.80)).

## The log

```
2026-12-02 15:51:29 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=26
2026-12-02 15:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=287,418,944,537 size=700x127
2026-12-02 15:53:12 UTC  CROP  P02 P02_c02.jpg scan_box=934,418,1648,525 size=700x105
2026-12-02 15:53:12 UTC  CROP  P03 P03_c01.jpg scan_box=270,492,373,585 size=700x632
2026-12-02 15:53:12 UTC  CROP  P05 P05_c01.jpg scan_box=975,500,1161,582 size=700x309
2026-12-02 15:53:12 UTC  CROP  P06 P06_c01.jpg scan_box=1144,492,1341,587 size=700x338
2026-12-02 15:53:12 UTC  CROP  P11 P11_c01.jpg scan_box=707,1407,1164,1509 size=700x156
2026-12-02 15:53:13 UTC  CROP  P16 P16_c01.jpg scan_box=267,1747,381,1830 size=700x510
2026-12-02 15:53:13 UTC  CROP  P27 P27_c01.jpg scan_box=3,367,276,767 size=478x700 on=page.jpg
2026-12-02 15:53:13 UTC  CROP  P28 P28_c01.jpg scan_box=3,802,427,1334 size=558x700 on=page.jpg
2026-12-02 15:53:13 UTC  CROP  P28 P28_c02.jpg scan_box=3,1106,515,1622 size=695x700 on=page.jpg
2026-12-02 15:53:13 UTC  CROP  P29 P29_c01.jpg scan_box=3,1306,399,1850 size=510x700 on=page.jpg
2026-12-02 15:53:13 UTC  CROP  P30 P30_c01.jpg scan_box=3,1857,443,2293 size=700x694 on=page.jpg
2026-12-02 15:53:14 UTC  CROP  P09 P09_c01.jpg scan_box=956,1056,1098,1147 size=700x449
2026-12-02 15:53:14 UTC  CROP  P12 P12_c01.jpg scan_box=968,1531,1079,1599 size=700x429
2026-12-02 15:53:14 UTC  CROP  P13 P13_c01.jpg scan_box=1137,1487,1350,1594 size=700x352
2026-12-02 15:53:14 UTC  CROP  P19 P19_c01.jpg scan_box=308,1910,449,2013 size=700x511
2026-12-02 15:56:19 UTC  READINGS  places=14 letters=14 seen_sha256=619afe892121c8eba9d74d0b8d18431544571bc2a3d992c3502b20bf5822bf7c
2026-12-02 15:59:10 UTC  APPLY  places=14 changed=9 page_sha256=3b7ae96b64ef6667b26626fa9ef0ee1c85d09975166dab24f9203aec3a264e69 answers_sha256=27c591d0c57dcb73f0eb428bb91338f534e677dab164dda94c1a340f09de3b8b unknown_commands=0
2026-12-02 15:59:10 UTC  DONE  all conditions hold
```
