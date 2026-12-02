# How the run worked: Q148s_01_148_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_01_148_007

Page: cote 148, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:39 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-02 15:50:51 UTC  CROP  P01 P01_c01.jpg scan_box=1250,87,1412,182 size=700x410
2026-12-02 15:50:51 UTC  CROP  P02 P02_c01.jpg scan_box=682,144,1221,272 size=700x166
2026-12-02 15:50:52 UTC  CROP  P03 P03_c01.jpg scan_box=642,213,874,325 size=700x338
2026-12-02 15:50:52 UTC  CROP  P03 P03_c02.jpg scan_box=849,243,1440,334 size=700x108
2026-12-02 15:50:52 UTC  CROP  P05 P05_c01.jpg scan_box=1488,254,1633,367 size=700x546
2026-12-02 15:50:52 UTC  CROP  P12 P12_c01.jpg scan_box=671,1078,1003,1206 size=700x270
2026-12-02 15:50:52 UTC  CROP  P16 P16_c01.jpg scan_box=188,1285,403,1511 size=666x700 on=G03
2026-12-02 15:50:52 UTC  CROP  P17 P17_c01.jpg scan_box=1021,1593,1248,1681 size=700x271
2026-12-02 15:50:53 UTC  CROP  P18 P18_c01.jpg scan_box=683,1821,976,1921 size=700x239
2026-12-02 15:50:53 UTC  CROP  P23 P23_c01.jpg scan_box=163,1966,308,2072 size=700x512
2026-12-02 15:50:53 UTC  CROP  P26 P26_c01.jpg scan_box=314,2046,402,2131 size=700x676
2026-12-02 15:50:53 UTC  CROP  P32 P32_c01.jpg scan_box=854,18,925,73 size=700x542 on=G01
2026-12-02 15:51:47 UTC  READINGS  places=11 letters=14 seen_sha256=1b0a54baa60d814009d45cad60bf15b0d9788c3548958f84e385d41d0d2bab1b
2026-12-02 15:53:13 UTC  CROP  P01 P01_c02.jpg scan_box=799,71,1419,188 size=700x132
2026-12-02 15:53:13 UTC  CROP  X01 X01_c01.jpg scan_box=312,1977,366,2045 size=556x700 on=G04
2026-12-02 15:53:13 UTC  CROP  X02 X02_c01.jpg scan_box=184,2044,255,2114 size=700x690 on=G04
2026-12-02 15:54:18 UTC  APPLY  places=11 changed=5 page_sha256=10fd0917102074acb6fd163a5449f5c167c82364e76a38e590e4ac46ff7bdbd6 answers_sha256=17181d6333f7f276223ea3bd8650527e29d45dd9d0713256d2cc8cd700a9655b unknown_commands=1
2026-12-02 15:54:18 UTC  DONE  all conditions hold
```
