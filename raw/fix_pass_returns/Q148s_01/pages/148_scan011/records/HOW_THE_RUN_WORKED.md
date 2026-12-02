# How the run worked: Q148s_01_148_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_01_148_011

Page: cote 148, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X02 (none (G04 x1.00)).

## The log

```
2026-12-02 15:58:32 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-02 15:59:27 UTC  CROP  P02 P02_c01.jpg scan_box=355,247,572,373 size=700x406
2026-12-02 15:59:27 UTC  CROP  P04 P04_c01.jpg scan_box=620,537,855,664 size=700x378
2026-12-02 15:59:27 UTC  CROP  P05 P05_c01.jpg scan_box=247,683,511,828 size=700x384
2026-12-02 15:59:28 UTC  CROP  P05 P05_c02.jpg scan_box=522,687,823,835 size=700x344
2026-12-02 15:59:28 UTC  CROP  P06 P06_c01.jpg scan_box=911,669,1475,785 size=700x144
2026-12-02 15:59:28 UTC  CROP  P07 P07_c01.jpg scan_box=1190,843,1610,938 size=700x158
2026-12-02 15:59:28 UTC  CROP  P08 P08_c01.jpg scan_box=1064,1115,1425,1228 size=700x219 on=G01
2026-12-02 15:59:28 UTC  CROP  P14 P14_c01.jpg scan_box=923,1931,1149,2014 size=700x257
2026-12-02 15:59:28 UTC  CROP  P15 P15_c01.jpg scan_box=915,2037,1198,2169 size=700x327
2026-12-02 15:59:29 UTC  CROP  P16 P16_c01.jpg scan_box=1423,2134,1618,2219 size=700x305
2026-12-02 15:59:29 UTC  CROP  P17 P17_c01.jpg scan_box=370,2221,581,2314 size=700x309
2026-12-02 15:59:29 UTC  CROP  P20 P20_c01.jpg scan_box=0,2205,179,2337 size=700x516 on=page.jpg
2026-12-02 16:00:40 UTC  READINGS  places=11 letters=13 seen_sha256=00c24a04d4deb31694cc6b37052e4ca5a33f093e6042be7683e1bb450cc1d327
2026-12-02 16:02:06 UTC  CROP  X01 X01_c01.jpg scan_box=1173,998,1613,1185 size=700x298 on=G01
2026-12-02 16:02:06 UTC  CROP  P07 P07_c02.jpg scan_box=249,1012,336,1100 size=692x700
2026-12-02 16:05:04 UTC  APPLY  places=11 changed=9 page_sha256=c5287615688fdf574bada556f44b07e7e335e79ed21f68bb02d106a492f7e951 answers_sha256=59b1385bdeb351883294f0e6d05725bdd7f4e2a23db0361923256c39a9546ba0 unknown_commands=0
2026-12-02 16:05:04 UTC  DONE  all conditions hold
```
