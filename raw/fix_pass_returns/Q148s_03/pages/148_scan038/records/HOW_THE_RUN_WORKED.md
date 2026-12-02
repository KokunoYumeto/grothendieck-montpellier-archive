# How the run worked: Q148s_03_148_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_03_148_038

Page: cote 148, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G07 x1.00)).

## The log

```
2026-12-02 15:49:12 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=30
2026-12-02 15:50:29 UTC  CROP  P02 P02_c01.jpg scan_box=1184,76,1279,158 size=700x604
2026-12-02 15:50:29 UTC  CROP  P23 P23_c01.jpg scan_box=896,1754,1026,1857 size=700x555 on=G07
2026-12-02 15:50:29 UTC  CROP  P24 P24_c01.jpg scan_box=678,1842,915,1934 size=700x272 on=G07
2026-12-02 15:50:29 UTC  CROP  P25 P25_c01.jpg scan_box=1094,1844,1210,1911 size=700x404
2026-12-02 15:50:29 UTC  CROP  P26 P26_c01.jpg scan_box=242,1936,578,2025 size=700x185
2026-12-02 15:50:30 UTC  CROP  P29 P29_c01.jpg scan_box=322,2124,466,2195 size=700x345
2026-12-02 15:50:30 UTC  CROP  P30 P30_c01.jpg scan_box=1136,2103,1465,2204 size=700x215
2026-12-02 15:50:30 UTC  CROP  P02 P02_c02.jpg scan_box=1249,39,1476,157 size=700x364
2026-12-02 15:51:30 UTC  CROP  P28 P28_c01.jpg scan_box=575,2120,671,2193 size=700x532 on=G07
2026-12-02 15:51:30 UTC  CROP  P02 P02_c03.jpg scan_box=583,173,648,227 size=700x582
2026-12-02 15:52:14 UTC  READINGS  places=8 letters=9 seen_sha256=6950d676fde956d5bea046ae884b3efde3e0b94647c10d5910722beb86d674db
2026-12-02 15:54:30 UTC  APPLY  places=8 changed=7 page_sha256=60d56c80b675c73f4447522f6aba70c4d177b72e03303f1a16975fcd33094420 answers_sha256=c72cbbb02100542ca09fb71cf8955e35963049bae796ca81efb245e847adc0b3 unknown_commands=0
2026-12-02 15:54:30 UTC  DONE  all conditions hold
```
