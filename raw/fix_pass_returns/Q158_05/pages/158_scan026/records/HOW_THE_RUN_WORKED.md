# How the run worked: Q158_05_158_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_05_158_026

Page: cote 158, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:00 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-02 11:58:22 UTC  CROP  P01 P01_c01.jpg scan_box=269,136,565,201 size=700x154
2026-12-02 11:58:23 UTC  CROP  P02 P02_c01.jpg scan_box=1316,87,1425,203 size=658x700
2026-12-02 11:58:23 UTC  CROP  P05 P05_c01.jpg scan_box=463,380,692,497 size=700x358
2026-12-02 11:58:23 UTC  CROP  P08 P08_c01.jpg scan_box=1189,701,1350,782 size=700x352
2026-12-02 11:58:23 UTC  CROP  P10 P10_c01.jpg scan_box=170,1134,252,1232 size=586x700
2026-12-02 11:58:23 UTC  CROP  P10 P10_c02.jpg scan_box=306,1031,703,1286 size=700x450
2026-12-02 11:58:23 UTC  CROP  P11 P11_c01.jpg scan_box=363,1617,860,1835 size=700x307
2026-12-02 11:58:24 UTC  CROP  P12 P12_c01.jpg scan_box=222,2015,369,2106 size=700x433
2026-12-02 11:58:24 UTC  CROP  P12 P12_c02.jpg scan_box=360,1989,1019,2084 size=700x101
2026-12-02 11:58:24 UTC  CROP  P13 P13_c01.jpg scan_box=1210,2107,1305,2188 size=700x597
2026-12-02 11:58:24 UTC  CROP  P14 P14_c01.jpg scan_box=850,2189,1056,2290 size=700x343
2026-12-02 11:58:24 UTC  CROP  P15 P15_c01.jpg scan_box=1429,2186,1577,2275 size=700x421
2026-12-02 11:58:25 UTC  CROP  P16 P16_c01.jpg scan_box=43,18,517,217 size=700x294 on=G01
2026-12-02 11:58:25 UTC  CROP  P17 P17_c01.jpg scan_box=31,180,345,458 size=700x620 on=G01
2026-12-02 11:59:25 UTC  CROP  P16 P16_c02.jpg scan_box=31,19,519,455 size=700x625 on=G01
2026-12-02 12:01:09 UTC  READINGS  places=12 letters=23 seen_sha256=3e5fd9e911fc36877b64f64cdd6e07dae3062a5fe6c70ff5d48ee505e4aafc5c
2026-12-02 12:02:51 UTC  APPLY  places=12 changed=1 page_sha256=6fd4a7fac846f6456cae8165b4c016b2c0b1eb524d8b761f0e85583631183ed7 answers_sha256=a6ab12aa060387a67129981ef7b8fe429218dda8fd3b47edf2bdacdc2c5a090e unknown_commands=0
2026-12-02 12:02:51 UTC  DONE  all conditions hold
2026-12-02 12:20:15 UTC  DONE  all conditions hold
2026-12-02 12:23:14 UTC  DONE  all conditions hold
```
