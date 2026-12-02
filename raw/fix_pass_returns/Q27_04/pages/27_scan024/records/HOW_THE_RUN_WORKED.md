# How the run worked: Q27_04_27_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_04_27_024

Page: cote 27, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:31 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-02 12:01:09 UTC  CROP  P01 P01_c01.jpg scan_box=1185,20,1589,127 size=700x185
2026-12-02 12:01:09 UTC  CROP  P03 P03_c01.jpg scan_box=906,181,1560,276 size=700x102
2026-12-02 12:01:09 UTC  CROP  P04 P04_c01.jpg scan_box=355,457,581,525 size=700x211
2026-12-02 12:01:09 UTC  CROP  P05 P05_c01.jpg scan_box=910,409,1050,520 size=700x555
2026-12-02 12:01:10 UTC  CROP  P06 P06_c01.jpg scan_box=1302,585,1561,659 size=700x200
2026-12-02 12:01:10 UTC  CROP  P06 P06_c02.jpg scan_box=368,506,813,586 size=700x126
2026-12-02 12:01:10 UTC  CROP  P07 P07_c01.jpg scan_box=392,705,870,799 size=700x138
2026-12-02 12:01:10 UTC  CROP  P10 P10_c01.jpg scan_box=387,815,722,898 size=700x173
2026-12-02 12:01:10 UTC  CROP  P11 P11_c01.jpg scan_box=1141,799,1284,869 size=700x343
2026-12-02 12:01:10 UTC  CROP  P12 P12_c01.jpg scan_box=961,925,1599,1039 size=700x125
2026-12-02 12:01:11 UTC  CROP  P13 P13_c01.jpg scan_box=395,1175,555,1238 size=700x276 on=G04
2026-12-02 12:01:11 UTC  CROP  P14 P14_c01.jpg scan_box=757,1238,885,1302 size=700x350
2026-12-02 12:01:11 UTC  CROP  P15 P15_c01.jpg scan_box=717,1315,815,1443 size=536x700
2026-12-02 12:02:28 UTC  READINGS  places=12 letters=23 seen_sha256=b170819ff7c2dd1f2057cff0175afea5dc16c3635e2c3169383c3f23a5b59a03
2026-12-02 12:03:06 UTC  CROP  P01 P01_c02.jpg scan_box=476,98,660,180 size=700x312
2026-12-02 12:04:51 UTC  APPLY  places=12 changed=5 page_sha256=fa385742c973cff3dcb3a6e6bcfa4375790692367b875bf28dc033a4a423fd48 answers_sha256=32244a35fcadba9cb3adca6da39fbc86ddc9916d79f9d121a5ef80a037c27930 unknown_commands=0
2026-12-02 12:04:51 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  APPLY  places=12 changed=5 page_sha256=fa385742c973cff3dcb3a6e6bcfa4375790692367b875bf28dc033a4a423fd48 answers_sha256=32244a35fcadba9cb3adca6da39fbc86ddc9916d79f9d121a5ef80a037c27930 unknown_commands=0
2026-12-02 12:17:12 UTC  DONE  all conditions hold
2026-12-02 12:22:47 UTC  DONE  all conditions hold
```
