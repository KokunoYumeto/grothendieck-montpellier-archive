# How the run worked: Q64_07_64_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_07_64_068

Page: cote 64, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:52 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=16
2026-12-02 13:01:30 UTC  CROP  P02 P02_c01.jpg scan_box=1200,212,1660,319 size=700x163
2026-12-02 13:01:30 UTC  CROP  P03 P03_c01.jpg scan_box=314,356,880,465 size=700x135
2026-12-02 13:01:31 UTC  CROP  P03 P03_c02.jpg scan_box=960,354,1253,425 size=700x170
2026-12-02 13:01:31 UTC  CROP  P04 P04_c01.jpg scan_box=1250,431,1395,550 size=700x574
2026-12-02 13:01:31 UTC  CROP  P07 P07_c01.jpg scan_box=1205,517,1357,624 size=700x493
2026-12-02 13:01:31 UTC  CROP  P08 P08_c01.jpg scan_box=840,794,1071,906 size=700x339
2026-12-02 13:01:31 UTC  CROP  P11 P11_c01.jpg scan_box=1130,1189,1413,1304 size=700x284
2026-12-02 13:01:32 UTC  CROP  P12 P12_c01.jpg scan_box=303,1398,592,1513 size=700x279
2026-12-02 13:01:32 UTC  CROP  P14 P14_c01.jpg scan_box=1147,1681,1539,1778 size=700x173
2026-12-02 13:01:32 UTC  CROP  P15 P15_c01.jpg scan_box=361,1818,787,1989 size=700x281
2026-12-02 13:01:32 UTC  CROP  P15 P15_c02.jpg scan_box=789,1786,1423,1962 size=700x194
2026-12-02 13:01:33 UTC  CROP  P16 P16_c01.jpg scan_box=579,2035,1047,2187 size=700x227 on=page.jpg
2026-12-02 13:01:33 UTC  CROP  X01 X01_c01.jpg scan_box=1063,234,1177,328 size=700x577 on=G02
2026-12-02 13:02:49 UTC  CROP  X02 X02_c01.jpg scan_box=967,2127,1631,2331 size=700x215 on=page.jpg
2026-12-02 13:03:27 UTC  READINGS  places=11 letters=21 seen_sha256=d630ea1233075c79dea7b6701fc779fad5937950e4052f25ce45bc1890b62c62
2026-12-02 13:06:49 UTC  APPLY  places=11 changed=4 page_sha256=50d94a9193f0f94ee4526f722d6fa9c58be2ef6bb81a0204c51c3964ed9efc96 answers_sha256=69d2b64eb06b6d9242fe02c63d49a43b29449cfd42a9f70e8ba7482c6ac5bfbc unknown_commands=0
2026-12-02 13:06:49 UTC  DONE  all conditions hold
2026-12-02 13:10:13 UTC  DONE  all conditions hold
```
