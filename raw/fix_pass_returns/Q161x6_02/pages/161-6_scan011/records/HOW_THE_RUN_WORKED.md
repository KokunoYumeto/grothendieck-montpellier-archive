# How the run worked: Q161x6_02_161-6_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_02_161-6_011

Page: cote 161-6, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:34 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=15
2026-12-02 12:31:07 UTC  CROP  P01 P01_c01.jpg scan_box=1420,168,1531,247 size=700x498
2026-12-02 12:31:07 UTC  CROP  P02 P02_c01.jpg scan_box=678,250,819,304 size=700x268
2026-12-02 12:31:07 UTC  CROP  P04 P04_c01.jpg scan_box=1426,324,1666,397 size=700x213
2026-12-02 12:31:08 UTC  CROP  P05 P05_c01.jpg scan_box=258,448,537,511 size=700x158
2026-12-02 12:31:08 UTC  CROP  P06 P06_c01.jpg scan_box=744,460,871,509 size=700x270
2026-12-02 12:31:08 UTC  CROP  P07 P07_c01.jpg scan_box=1147,453,1289,502 size=700x242
2026-12-02 12:31:08 UTC  CROP  P08 P08_c01.jpg scan_box=1404,455,1534,505 size=700x269
2026-12-02 12:31:08 UTC  CROP  P09 P09_c01.jpg scan_box=804,522,942,580 size=700x294
2026-12-02 12:31:09 UTC  CROP  P11 P11_c01.jpg scan_box=1351,634,1623,723 size=700x229
2026-12-02 12:31:09 UTC  CROP  P12 P12_c01.jpg scan_box=566,735,714,796 size=700x289
2026-12-02 12:31:09 UTC  CROP  P14 P14_c01.jpg scan_box=1178,728,1612,802 size=700x119
2026-12-02 12:31:09 UTC  CROP  P15 P15_c01.jpg scan_box=1494,852,1662,932 size=700x333
2026-12-02 12:31:56 UTC  READINGS  places=12 letters=24 seen_sha256=8a889754ec9fc57048686d0ea2a7a42aef3b1304547a77b4ee84a2cec4097899
2026-12-02 12:32:58 UTC  CROP  P15 P15_c02.jpg scan_box=1608,853,1663,917 size=602x700
2026-12-02 12:34:04 UTC  CROP  X01 X01_c01.jpg scan_box=1380,252,1606,305 size=700x164 on=G01
2026-12-02 12:35:39 UTC  APPLY  places=12 changed=5 page_sha256=b1e01f12c1ec9b74690e77c81d12f95ea90e24860cdf12f4117c3e74bbc982bc answers_sha256=180d9489afdbaeb23dbdb6228f6078a06c7e4e2634f150d3de80d4c9d4cf9202 unknown_commands=0
2026-12-02 12:35:39 UTC  DONE  all conditions hold
2026-12-02 12:56:17 UTC  DONE  all conditions hold
```
