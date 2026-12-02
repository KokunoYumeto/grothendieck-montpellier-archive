# How the run worked: Q31_01_31_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_01_31_057

Page: cote 31, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:01 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 09:20:56 UTC  CROP  P02 P02_c01.jpg scan_box=79,59,652,316 size=700x314 on=page.jpg
2026-12-02 09:20:56 UTC  CROP  P04 P04_c01.jpg scan_box=517,39,766,427 size=449x700 on=page.jpg
2026-12-02 09:20:57 UTC  CROP  P05 P05_c01.jpg scan_box=1291,15,1485,170 size=700x559 on=page.jpg
2026-12-02 09:20:57 UTC  CROP  P06 P06_c01.jpg scan_box=1122,140,1331,243 size=700x345
2026-12-02 09:20:57 UTC  CROP  P09 P09_c01.jpg scan_box=707,418,826,492 size=700x435
2026-12-02 09:20:57 UTC  CROP  P12 P12_c01.jpg scan_box=1371,566,1525,645 size=700x359
2026-12-02 09:20:57 UTC  CROP  P13 P13_c01.jpg scan_box=292,755,475,822 size=700x256
2026-12-02 09:20:57 UTC  CROP  P14 P14_c01.jpg scan_box=753,837,1365,918 size=700x93
2026-12-02 09:20:57 UTC  CROP  P15 P15_c01.jpg scan_box=634,921,723,1014 size=670x700
2026-12-02 09:20:58 UTC  CROP  P16 P16_c01.jpg scan_box=778,922,933,1016 size=700x425
2026-12-02 09:20:58 UTC  CROP  P17 P17_c01.jpg scan_box=1007,928,1335,1016 size=700x188
2026-12-02 09:20:58 UTC  CROP  P18 P18_c01.jpg scan_box=706,1441,1254,1609 size=700x215
2026-12-02 09:20:58 UTC  CROP  P19 P19_c01.jpg scan_box=468,1613,916,1750 size=700x214
2026-12-02 09:20:58 UTC  CROP  P20 P20_c01.jpg scan_box=379,1848,479,1946 size=700x686
2026-12-02 09:20:58 UTC  CROP  P20 P20_c02.jpg scan_box=1189,1812,1600,1937 size=700x213
2026-12-02 09:20:59 UTC  CROP  P21 P21_c01.jpg scan_box=356,1932,695,2045 size=700x233
2026-12-02 09:20:59 UTC  CROP  P21 P21_c02.jpg scan_box=1113,1925,1633,2027 size=700x137
2026-12-02 09:22:17 UTC  READINGS  places=15 letters=30 seen_sha256=7af9d07f7bf6f982632d93d6c57a19d146f9b69925702b9dbc0c5ebb1bcda4a1
2026-12-02 09:26:57 UTC  APPLY  places=15 changed=7 page_sha256=a6171f1947a4a37224038afd02c4aa8d771cce7b2d5032daa105263f3aa51fb9 answers_sha256=3e0f5ffa66aa0149a568e9d31fb01d1e623385cd0b43d08d2f80b85ceb590b93 unknown_commands=0
2026-12-02 09:26:57 UTC  DONE  all conditions hold
2026-12-02 09:38:57 UTC  APPLY  places=15 changed=7 page_sha256=a6171f1947a4a37224038afd02c4aa8d771cce7b2d5032daa105263f3aa51fb9 answers_sha256=01b79336a068309ca0a30e9bcf6c1146c6f9ea495ea36955218321ff2997419c unknown_commands=0
2026-12-02 09:38:57 UTC  DONE  all conditions hold
2026-12-02 09:40:54 UTC  DONE  all conditions hold
```
