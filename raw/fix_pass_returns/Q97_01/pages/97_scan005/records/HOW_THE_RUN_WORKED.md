# How the run worked: Q97_01_97_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_01_97_005

Page: cote 97, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:23:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:57 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 08:33:22 UTC  CROP  P01 P01_c01.jpg scan_box=212,304,458,372 size=700x193
2026-12-02 08:33:22 UTC  CROP  P01 P01_c02.jpg scan_box=463,268,999,398 size=700x170
2026-12-02 08:33:22 UTC  CROP  P02 P02_c01.jpg scan_box=1245,385,1659,517 size=700x223
2026-12-02 08:33:23 UTC  CROP  P03 P03_c01.jpg scan_box=791,465,999,585 size=700x404
2026-12-02 08:33:23 UTC  CROP  P04 P04_c01.jpg scan_box=884,594,1044,657 size=700x276
2026-12-02 08:33:23 UTC  CROP  P05 P05_c01.jpg scan_box=1180,593,1346,658 size=700x274
2026-12-02 08:33:23 UTC  CROP  P07 P07_c01.jpg scan_box=870,835,1024,960 size=700x568
2026-12-02 08:33:23 UTC  CROP  P07 P07_c02.jpg scan_box=1218,742,1659,854 size=700x178
2026-12-02 08:33:23 UTC  CROP  P08 P08_c01.jpg scan_box=1009,1087,1271,1242 size=700x414
2026-12-02 08:33:24 UTC  CROP  P09 P09_c01.jpg scan_box=417,1333,828,1537 size=700x347
2026-12-02 08:33:24 UTC  CROP  P10 P10_c01.jpg scan_box=1206,1496,1456,1645 size=700x417
2026-12-02 08:33:24 UTC  CROP  P12 P12_c01.jpg scan_box=743,1651,1069,1731 size=700x172
2026-12-02 08:33:24 UTC  CROP  P14 P14_c01.jpg scan_box=199,1842,385,1943 size=700x380
2026-12-02 08:33:24 UTC  CROP  P16 P16_c01.jpg scan_box=260,1921,539,2012 size=700x228
2026-12-02 08:33:24 UTC  CROP  P17 P17_c01.jpg scan_box=570,1974,901,2066 size=700x195
2026-12-02 08:33:24 UTC  CROP  P18 P18_c01.jpg scan_box=503,2053,669,2125 size=700x304
2026-12-02 08:33:25 UTC  CROP  P18 P18_c02.jpg scan_box=1444,2026,1633,2085 size=700x219
2026-12-02 08:33:25 UTC  CROP  P19 P19_c01.jpg scan_box=955,72,1568,194 size=700x139 on=page.jpg
2026-12-02 08:34:09 UTC  CROP  P08 P08_c02.jpg scan_box=1271,1081,1432,1178 size=700x422
2026-12-02 08:34:09 UTC  CROP  P19 P19_c02.jpg scan_box=724,269,1000,326 size=700x145 on=G01
2026-12-02 08:35:55 UTC  READINGS  places=16 letters=32 seen_sha256=f16978fa7d5c44a85d7b8be11949dd00613c7550d056d2c18f728adf8acc4ce0
2026-12-02 08:36:52 UTC  CROP  P02 P02_c02.jpg scan_box=1448,390,1523,435 size=700x420
2026-12-02 08:39:00 UTC  APPLY  places=16 changed=4 page_sha256=eaa74fd1e0089121dc497334704c0bea25f6be7c7349e6ec4b0b9a9880fc9a72 answers_sha256=73559d1b22a05ba85fdf52bcefae209a7a61a6e78f393a3f66648a18cb0808c0 unknown_commands=0
2026-12-02 08:39:00 UTC  DONE  all conditions hold
2026-12-02 09:22:31 UTC  APPLY  places=16 changed=4 page_sha256=eaa74fd1e0089121dc497334704c0bea25f6be7c7349e6ec4b0b9a9880fc9a72 answers_sha256=47544dbb4779333e14b165921d0e43eaa4c76b3be9c586284fc2a82ec9040e73 unknown_commands=0
2026-12-02 09:22:32 UTC  DONE  all conditions hold
2026-12-02 09:23:43 UTC  DONE  all conditions hold
```
