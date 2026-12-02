# How the run worked: Q158_14_158_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_14_158_079

Page: cote 158, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:15 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=26
2026-12-02 12:48:26 UTC  CROP  P02 P02_c01.jpg scan_box=1303,197,1481,324 size=700x499
2026-12-02 12:48:26 UTC  CROP  P03 P03_c01.jpg scan_box=373,555,691,645 size=700x198
2026-12-02 12:48:26 UTC  CROP  P04 P04_c01.jpg scan_box=1001,536,1198,612 size=700x270
2026-12-02 12:48:27 UTC  CROP  P04 P04_c02.jpg scan_box=1132,437,1665,536 size=700x130
2026-12-02 12:48:27 UTC  CROP  P05 P05_c01.jpg scan_box=679,620,906,703 size=700x256
2026-12-02 12:48:27 UTC  CROP  P06 P06_c01.jpg scan_box=99,730,468,1112 size=676x700
2026-12-02 12:48:28 UTC  CROP  P08 P08_c01.jpg scan_box=873,894,991,1018 size=666x700
2026-12-02 12:48:28 UTC  CROP  P12 P12_c01.jpg scan_box=1145,919,1563,1104 size=700x310
2026-12-02 12:48:28 UTC  CROP  P13 P13_c01.jpg scan_box=230,1192,557,1287 size=700x203
2026-12-02 12:48:29 UTC  CROP  P14 P14_c01.jpg scan_box=822,1238,996,1399 size=700x648
2026-12-02 12:48:29 UTC  CROP  P16 P16_c01.jpg scan_box=1040,1215,1180,1329 size=700x570
2026-12-02 12:48:29 UTC  CROP  P18 P18_c01.jpg scan_box=1040,1343,1292,1501 size=700x439
2026-12-02 12:48:30 UTC  CROP  P21 P21_c01.jpg scan_box=414,1702,842,1856 size=700x252
2026-12-02 12:48:30 UTC  CROP  P24 P24_c01.jpg scan_box=1111,1804,1557,1936 size=700x207
2026-12-02 12:50:22 UTC  READINGS  places=18 letters=36 seen_sha256=0116d1249d0ec7d164397fe2d4e2d0329c9778e251410f1ca7149f0b76f40a1a
2026-12-02 12:51:16 UTC  CROP  P02 P02_c02.jpg scan_box=540,234,779,325 size=700x267
2026-12-02 12:51:17 UTC  CROP  P02 P02_c03.jpg scan_box=912,324,1060,405 size=700x383
2026-12-02 12:51:17 UTC  CROP  P12 P12_c02.jpg scan_box=1177,1033,1256,1107 size=700x656
2026-12-02 12:52:02 UTC  CROP  P02 P02_c04.jpg scan_box=698,327,832,410 size=700x434
2026-12-02 12:52:02 UTC  CROP  P02 P02_c05.jpg scan_box=244,1290,513,1384 size=700x245 on=G02
2026-12-02 12:53:33 UTC  APPLY  places=18 changed=5 page_sha256=be2d7dcf2e179c9b6a8ce82e45bf45f89515b7643fd4d99b83cacdf01f50deb1 answers_sha256=5eb5bee20cba67e94d6ea1b29458c7151b9f9cbbacdef9255fb1e9ae1c9d605b unknown_commands=0
2026-12-02 12:53:34 UTC  DONE  all conditions hold
2026-12-02 13:15:44 UTC  DONE  all conditions hold
```
