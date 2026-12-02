# How the run worked: Q80_08_80_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_08_80_050

Page: cote 80, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:39 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=16
2026-12-02 11:55:58 UTC  CROP  P01 P01_c01.jpg scan_box=579,74,988,171 size=700x166
2026-12-02 11:55:58 UTC  CROP  P06 P06_c01.jpg scan_box=814,302,906,388 size=700x654
2026-12-02 11:55:58 UTC  CROP  P07 P07_c01.jpg scan_box=1030,306,1123,388 size=700x617
2026-12-02 11:55:58 UTC  CROP  P08 P08_c01.jpg scan_box=1062,394,1152,475 size=700x630
2026-12-02 11:55:58 UTC  CROP  P09 P09_c01.jpg scan_box=467,449,909,564 size=700x182
2026-12-02 11:55:59 UTC  CROP  P11 P11_c01.jpg scan_box=1297,586,1585,681 size=700x231
2026-12-02 11:55:59 UTC  CROP  P12 P12_c01.jpg scan_box=998,701,1097,764 size=700x445
2026-12-02 11:55:59 UTC  CROP  P13 P13_c01.jpg scan_box=893,953,1604,1101 size=700x146
2026-12-02 11:55:59 UTC  CROP  P14 P14_c01.jpg scan_box=1204,1988,1399,2060 size=700x258
2026-12-02 11:55:59 UTC  CROP  P15 P15_c01.jpg scan_box=1579,1967,1624,2045 size=404x700
2026-12-02 11:55:59 UTC  CROP  P17 P17_c01.jpg scan_box=15,1376,256,1915 size=313x700
2026-12-02 11:55:59 UTC  CROP  X01 X01_c01.jpg scan_box=902,2175,1013,2257 size=700x517 on=G03
2026-12-02 11:57:20 UTC  CROP  P01 P01_c02.jpg scan_box=587,77,652,146 size=659x700
2026-12-02 11:58:19 UTC  READINGS  places=11 letters=21 seen_sha256=52803be771579816b900f2f3de606b3b7f38011b147f328537a3426dc41d2d9c
2026-12-02 11:59:15 UTC  CROP  X01 X01_c02.jpg scan_box=579,1024,826,1140 size=700x329 on=G02
2026-12-02 12:00:25 UTC  APPLY  places=11 changed=4 page_sha256=e9ad7e130bcc16a6b6f4cc409447116fbd32caf23543ccec4e49d5b09a6577e5 answers_sha256=8e6e3724ae4c1482f81d04609f6a958a57b181de016294b878eedbd88e73c4a0 unknown_commands=0
2026-12-02 12:00:26 UTC  DONE  all conditions hold
2026-12-02 12:10:47 UTC  DONE  all conditions hold
```
