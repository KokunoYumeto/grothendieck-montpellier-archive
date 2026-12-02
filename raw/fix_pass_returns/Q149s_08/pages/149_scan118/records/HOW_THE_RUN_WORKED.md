# How the run worked: Q149s_08_149_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_08_149_118

Page: cote 149, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:20 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=14
2026-12-02 15:42:40 UTC  CROP  P01 P01_c01.jpg scan_box=610,91,690,160 size=700x604
2026-12-02 15:42:40 UTC  CROP  P02 P02_c01.jpg scan_box=779,167,863,254 size=676x700
2026-12-02 15:42:41 UTC  CROP  P03 P03_c01.jpg scan_box=1066,166,1145,244 size=700x691
2026-12-02 15:42:41 UTC  CROP  P04 P04_c01.jpg scan_box=1189,269,1295,367 size=700x647
2026-12-02 15:42:41 UTC  CROP  P05 P05_c01.jpg scan_box=944,401,1087,501 size=700x490
2026-12-02 15:42:41 UTC  CROP  P06 P06_c01.jpg scan_box=1021,549,1211,637 size=700x324
2026-12-02 15:42:41 UTC  CROP  P07 P07_c01.jpg scan_box=912,943,1183,1054 size=700x287
2026-12-02 15:42:42 UTC  CROP  P07 P07_c02.jpg scan_box=1269,942,1531,1053 size=700x297
2026-12-02 15:42:42 UTC  CROP  P08 P08_c01.jpg scan_box=834,1073,1536,1205 size=700x132
2026-12-02 15:42:42 UTC  CROP  P09 P09_c01.jpg scan_box=267,1317,415,1384 size=700x317
2026-12-02 15:42:42 UTC  CROP  P11 P11_c01.jpg scan_box=647,1755,994,1885 size=700x262
2026-12-02 15:42:42 UTC  CROP  P11 P11_c02.jpg scan_box=1230,1861,1607,1978 size=700x217
2026-12-02 15:42:42 UTC  CROP  P14 P14_c01.jpg scan_box=243,2240,388,2322 size=700x396
2026-12-02 15:42:43 UTC  CROP  P16 P16_c01.jpg scan_box=22,594,291,886 size=645x700
2026-12-02 15:42:43 UTC  CROP  P17 P17_c01.jpg scan_box=30,1002,348,1404 size=554x700
2026-12-02 15:45:37 UTC  READINGS  places=13 letters=19 seen_sha256=3a5e2149affd87da051bc0756264b9d21eca9cdcd0c6b944a061864b93cbe8c9
2026-12-02 15:49:10 UTC  CROP  P16 P16_c02.jpg scan_box=11,550,307,889 size=611x700 on=page.jpg
2026-12-02 15:51:10 UTC  APPLY  places=13 changed=3 page_sha256=42d93763989935db6b88332cbebe3d8a695205e901a1874466c78f9960b84e00 answers_sha256=e97e1cf5c170f956fb15ee4bf1407720594b25a8edcade7567d14fbdced25578 unknown_commands=0
2026-12-02 15:51:10 UTC  DONE  all conditions hold
```
