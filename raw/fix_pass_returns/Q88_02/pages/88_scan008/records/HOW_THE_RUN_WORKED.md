# How the run worked: Q88_02_88_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_02_88_008

Page: cote 88, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:05 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=6
2026-12-02 11:35:46 UTC  CROP  P01 P01_c01.jpg scan_box=514,188,1028,253 size=700x89
2026-12-02 11:35:46 UTC  CROP  P01 P01_c02.jpg scan_box=726,371,921,477 size=700x381
2026-12-02 11:35:47 UTC  CROP  P02 P02_c01.jpg scan_box=574,720,1116,904 size=700x238
2026-12-02 11:35:47 UTC  CROP  P03 P03_c01.jpg scan_box=752,1232,843,1288 size=700x431
2026-12-02 11:35:47 UTC  CROP  P04 P04_c01.jpg scan_box=803,1481,1029,1611 size=700x403
2026-12-02 11:35:47 UTC  CROP  P05 P05_c01.jpg scan_box=490,1736,843,1826 size=700x178
2026-12-02 11:35:47 UTC  CROP  P06 P06_c01.jpg scan_box=183,1932,334,1997 size=700x301
2026-12-02 11:35:47 UTC  CROP  P06 P06_c02.jpg scan_box=115,2198,282,2274 size=700x319
2026-12-02 11:35:47 UTC  CROP  P07 P07_c01.jpg scan_box=1350,1928,1665,2172 size=700x542
2026-12-02 11:36:10 UTC  CROP  P07 P07_c02.jpg scan_box=1225,2049,1663,2161 size=700x179 on=G06
2026-12-02 11:37:01 UTC  READINGS  places=7 letters=13 seen_sha256=f3404dea335d481ce84bcfacee3dcd8aef7e3a3c65f56e19a8a135016b0c530c
2026-12-02 11:39:57 UTC  APPLY  places=7 changed=4 page_sha256=93b8ab504d62496e5f2c2d6ba9543050a29b9ea09195a7bbfc9cde3e57c53b28 answers_sha256=2605a4000dd564c17de6214d116346c2dd4e0ced7d91d363c24957353012fbe8 unknown_commands=0
2026-12-02 11:39:57 UTC  DONE  all conditions hold
2026-12-02 12:18:57 UTC  DONE  all conditions hold
```
