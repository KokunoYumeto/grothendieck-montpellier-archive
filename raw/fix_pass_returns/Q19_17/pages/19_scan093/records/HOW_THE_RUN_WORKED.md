# How the run worked: Q19_17_19_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_17_19_093

Page: cote 19, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:36 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=20
2026-12-02 11:38:08 UTC  CROP  P01 P01_c01.jpg scan_box=257,103,455,160 size=700x202
2026-12-02 11:38:09 UTC  CROP  P02 P02_c01.jpg scan_box=978,101,1069,160 size=700x454
2026-12-02 11:38:09 UTC  CROP  P03 P03_c01.jpg scan_box=1269,91,1427,166 size=700x332
2026-12-02 11:38:09 UTC  CROP  P06 P06_c01.jpg scan_box=837,297,962,355 size=700x325
2026-12-02 11:38:09 UTC  CROP  P07 P07_c01.jpg scan_box=1266,278,1337,352 size=672x700
2026-12-02 11:38:09 UTC  CROP  P09 P09_c01.jpg scan_box=668,341,723,405 size=602x700
2026-12-02 11:38:10 UTC  CROP  P09 P09_c02.jpg scan_box=1318,315,1361,369 size=557x700
2026-12-02 11:38:10 UTC  CROP  P11 P11_c01.jpg scan_box=1271,384,1456,446 size=700x235
2026-12-02 11:38:10 UTC  CROP  P12 P12_c01.jpg scan_box=604,582,969,668 size=700x165 on=G02
2026-12-02 11:38:10 UTC  CROP  P13 P13_c01.jpg scan_box=1167,758,1231,845 size=515x700
2026-12-02 11:38:10 UTC  CROP  P14 P14_c01.jpg scan_box=576,957,660,1031 size=700x617
2026-12-02 11:38:10 UTC  CROP  P15 P15_c01.jpg scan_box=969,902,1294,997 size=700x205
2026-12-02 11:38:11 UTC  CROP  P17 P17_c01.jpg scan_box=1176,1249,1290,1331 size=700x504
2026-12-02 11:38:11 UTC  CROP  P18 P18_c01.jpg scan_box=1390,1229,1585,1310 size=700x291
2026-12-02 11:38:11 UTC  CROP  P19 P19_c01.jpg scan_box=512,1453,665,1506 size=700x242
2026-12-02 11:39:12 UTC  CROP  P09 P09_c03.jpg scan_box=723,304,1300,398 size=700x114
2026-12-02 11:39:12 UTC  CROP  P20 P20_c01.jpg scan_box=1304,1495,1663,1601 size=700x207
2026-12-02 11:40:19 UTC  READINGS  places=17 letters=34 seen_sha256=e5660f4c8de40d3546ab67077cfd9e97e432a569071e9a5bfc3330a1f9e2b474
2026-12-02 11:42:26 UTC  CROP  X01 X01_c01.jpg scan_box=1370,356,1455,405 size=700x404 on=G01
2026-12-02 11:44:38 UTC  APPLY  places=17 changed=4 page_sha256=305305d770b3a00021fb319015780176d046eece055de9c170588a77a2a4b411 answers_sha256=df452418b6890ad309f85b7b8c796c3cd4f4c2df7c74f7e61168790b034edfea unknown_commands=0
2026-12-02 11:44:38 UTC  DONE  all conditions hold
2026-12-02 12:01:24 UTC  DONE  all conditions hold
```
