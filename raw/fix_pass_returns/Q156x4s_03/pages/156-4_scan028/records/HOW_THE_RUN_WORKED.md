# How the run worked: Q156x4s_03_156-4_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_03_156-4_028

Page: cote 156-4, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:01 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 15:43:50 UTC  CROP  P01 P01_c01.jpg scan_box=257,144,443,245 size=700x380
2026-12-02 15:43:50 UTC  CROP  P02 P02_c01.jpg scan_box=954,120,1248,236 size=700x276
2026-12-02 15:43:51 UTC  CROP  P03 P03_c01.jpg scan_box=284,255,355,331 size=654x700
2026-12-02 15:43:51 UTC  CROP  P04 P04_c01.jpg scan_box=733,231,961,357 size=700x387
2026-12-02 15:43:51 UTC  CROP  P05 P05_c01.jpg scan_box=816,325,979,410 size=700x365
2026-12-02 15:43:51 UTC  CROP  P06 P06_c01.jpg scan_box=986,334,1127,403 size=700x343
2026-12-02 15:43:52 UTC  CROP  P07 P07_c01.jpg scan_box=1261,310,1482,396 size=700x272
2026-12-02 15:43:52 UTC  CROP  P12 P12_c01.jpg scan_box=1499,1226,1605,1291 size=700x429
2026-12-02 15:43:52 UTC  CROP  P16 P16_c01.jpg scan_box=871,1569,965,1666 size=678x700
2026-12-02 15:43:52 UTC  CROP  P19 P19_c01.jpg scan_box=612,1913,786,2022 size=700x439
2026-12-02 15:43:52 UTC  CROP  P20 P20_c01.jpg scan_box=7,1395,447,1981 size=526x700 on=page.jpg
2026-12-02 15:44:58 UTC  READINGS  places=11 letters=18 seen_sha256=f84e7983c00e26e322827c41497cb7bf45e545662b47f178142ee290664b1fee
2026-12-02 15:45:58 UTC  CROP  P07 P07_c02.jpg scan_box=291,449,383,531 size=700x624
2026-12-02 15:46:51 UTC  APPLY  places=11 changed=5 page_sha256=49efe2ab6d3ae763c52eeeb711f99c54ccada1f167fb0ccb16ab29b61d7c2be4 answers_sha256=1282d943b8b13cc95dcbae560cb513d005ec8e3d1352013257cff397e3a6c92f unknown_commands=0
2026-12-02 15:46:51 UTC  DONE  all conditions hold
```
