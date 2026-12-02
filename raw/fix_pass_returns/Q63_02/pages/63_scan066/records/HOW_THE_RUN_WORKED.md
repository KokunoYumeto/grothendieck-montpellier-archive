# How the run worked: Q63_02_63_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_02_63_066

Page: cote 63, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 13:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:21 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-02 13:03:47 UTC  CROP  P02 P02_c01.jpg scan_box=21,186,339,316 size=700x286
2026-12-02 13:03:47 UTC  CROP  P02 P02_c02.jpg scan_box=31,332,399,408 size=700x145
2026-12-02 13:03:47 UTC  CROP  P03 P03_c01.jpg scan_box=511,495,862,577 size=700x164
2026-12-02 13:03:48 UTC  CROP  P05 P05_c01.jpg scan_box=255,744,451,855 size=700x396
2026-12-02 13:03:48 UTC  CROP  P05 P05_c02.jpg scan_box=959,703,1401,828 size=700x198
2026-12-02 13:03:48 UTC  CROP  P05 P05_c03.jpg scan_box=172,938,606,1088 size=700x242
2026-12-02 13:03:48 UTC  CROP  P06 P06_c01.jpg scan_box=993,1207,1169,1297 size=700x358
2026-12-02 13:03:49 UTC  CROP  P07 P07_c01.jpg scan_box=529,1487,636,1565 size=700x510
2026-12-02 13:03:49 UTC  CROP  P07 P07_c02.jpg scan_box=331,1623,632,1719 size=700x223
2026-12-02 13:03:49 UTC  CROP  P08 P08_c01.jpg scan_box=738,1753,842,1901 size=492x700
2026-12-02 13:03:49 UTC  CROP  P09 P09_c01.jpg scan_box=161,1974,259,2108 size=512x700
2026-12-02 13:05:04 UTC  READINGS  places=7 letters=14 seen_sha256=8f6de137bb0de1bcd9ce860f1f8d528a17d946c800a1f38a83a4ac55b9ba3acd
2026-12-02 13:05:56 UTC  CROP  P05 P05_c04.jpg scan_box=800,929,898,978 size=700x350
2026-12-02 13:05:56 UTC  CROP  X01 X01_c01.jpg scan_box=82,650,222,737 size=700x435 on=G02
2026-12-02 13:07:50 UTC  APPLY  places=7 changed=1 page_sha256=7e06e00656790733391779f383d27d7695a4fbe9afba5732cdfd2c100a936b09 answers_sha256=1a67e72870be7171ecaff135ed62d56de286331a8ffba0700a700cc9d4ac627b unknown_commands=0
2026-12-02 13:07:50 UTC  DONE  all conditions hold
2026-12-02 13:46:45 UTC  DONE  all conditions hold
```
