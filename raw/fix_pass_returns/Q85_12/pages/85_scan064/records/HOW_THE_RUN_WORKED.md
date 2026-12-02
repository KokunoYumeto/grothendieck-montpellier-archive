# How the run worked: Q85_12_85_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_12_85_064

Page: cote 85, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:00 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=28
2026-12-02 11:38:40 UTC  CROP  P06 P06_c01.jpg scan_box=710,467,1074,577 size=700x212
2026-12-02 11:38:40 UTC  CROP  P07 P07_c01.jpg scan_box=1407,460,1666,596 size=700x368
2026-12-02 11:38:41 UTC  CROP  P12 P12_c01.jpg scan_box=983,740,1257,841 size=700x258
2026-12-02 11:38:41 UTC  CROP  P19 P19_c01.jpg scan_box=345,1145,476,1223 size=700x417
2026-12-02 11:38:41 UTC  CROP  P20 P20_c01.jpg scan_box=673,1114,1293,1229 size=700x130
2026-12-02 11:38:41 UTC  CROP  P21 P21_c01.jpg scan_box=576,1302,1165,1584 size=700x335
2026-12-02 11:38:41 UTC  CROP  P26 P26_c01.jpg scan_box=774,1706,1376,1827 size=700x141
2026-12-02 11:38:41 UTC  CROP  P26 P26_c02.jpg scan_box=1358,1690,1544,1755 size=700x245
2026-12-02 11:38:42 UTC  CROP  P27 P27_c01.jpg scan_box=814,1835,897,1947 size=519x700
2026-12-02 11:38:42 UTC  CROP  P28 P28_c01.jpg scan_box=1267,1834,1389,1887 size=700x304
2026-12-02 11:38:42 UTC  CROP  P01 P01_c01.jpg scan_box=261,210,700,292 size=700x131
2026-12-02 11:40:21 UTC  READINGS  places=11 letters=22 seen_sha256=ca07c65f23365cd6ca04dbefd41f244e2f9c7ba450632147c48867833c000b9d
2026-12-02 11:42:04 UTC  CROP  P20 P20_c02.jpg scan_box=250,1230,601,1317 size=700x174
2026-12-02 11:42:04 UTC  CROP  P26 P26_c03.jpg scan_box=279,1862,387,1942 size=700x519
2026-12-02 11:43:53 UTC  APPLY  places=11 changed=5 page_sha256=9acb21ab5418e29b15a824b42bdef4d4da6d5d43ac2b7c71ab4649818537a4ba answers_sha256=f6d6343a9d5f0d59fe46d9e945f8577209d75479cbd64559a1b7fc13b1913f88 unknown_commands=0
2026-12-02 11:43:53 UTC  DONE  all conditions hold
2026-12-02 12:08:20 UTC  DONE  all conditions hold
```
