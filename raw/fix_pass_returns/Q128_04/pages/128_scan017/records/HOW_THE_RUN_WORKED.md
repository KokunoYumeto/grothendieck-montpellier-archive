# How the run worked: Q128_04_128_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_04_128_017

Page: cote 128, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 19:13:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:07:41 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-02 19:08:37 UTC  CROP  P01 P01_c01.jpg scan_box=300,85,396,159 size=700x540
2026-12-02 19:08:38 UTC  CROP  P08 P08_c01.jpg scan_box=399,748,514,839 size=700x554
2026-12-02 19:08:38 UTC  CROP  P08 P08_c02.jpg scan_box=620,736,860,831 size=700x277
2026-12-02 19:08:38 UTC  CROP  P10 P10_c01.jpg scan_box=1029,826,1271,929 size=700x298
2026-12-02 19:08:38 UTC  CROP  P12 P12_c01.jpg scan_box=1474,818,1638,920 size=700x435
2026-12-02 19:08:38 UTC  CROP  P14 P14_c01.jpg scan_box=1110,1044,1202,1109 size=700x495
2026-12-02 19:08:39 UTC  CROP  P14 P14_c02.jpg scan_box=866,1142,1073,1241 size=700x335
2026-12-02 19:08:39 UTC  CROP  P15 P15_c01.jpg scan_box=415,1188,540,1279 size=700x510
2026-12-02 19:08:39 UTC  CROP  P20 P20_c01.jpg scan_box=966,1666,1559,1780 size=700x135
2026-12-02 19:08:39 UTC  CROP  P21 P21_c01.jpg scan_box=577,1818,675,1891 size=700x521
2026-12-02 19:08:39 UTC  CROP  P24 P24_c01.jpg scan_box=765,1973,927,2037 size=700x277
2026-12-02 19:08:40 UTC  CROP  P24 P24_c02.jpg scan_box=1250,1948,1458,2017 size=700x232
2026-12-02 19:08:40 UTC  CROP  P26 P26_c01.jpg scan_box=1100,2031,1500,2100 size=700x121
2026-12-02 19:10:23 UTC  READINGS  places=11 letters=22 seen_sha256=440617b8b87b4b554a32a6cde79eeff32a2ca37d38453ecf9967ee1eb5256abf
2026-12-02 19:12:15 UTC  CROP  P06 P06_c01.jpg scan_box=1064,541,1296,622 size=700x244 on=G02
2026-12-02 19:13:00 UTC  CROP  P22 P22_c01.jpg scan_box=796,1931,870,1991 size=700x568 on=G05
2026-12-02 19:13:47 UTC  APPLY  places=11 changed=6 page_sha256=c0faa04d7b235032fd9c11dfd1c521443b2c0d81b46aad45f5fa3ce4a8b3f003 answers_sha256=94a27a5e34088478e3e2081611a99d7c2d5139572857b027a74c070fb315995f unknown_commands=0
2026-12-02 19:13:48 UTC  DONE  all conditions hold
```
