# How the run worked: Q59_06_59_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_06_59_009

Page: cote 59, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:30 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=24
2026-12-03 15:00:24 UTC  CROP  P01 P01_c01.jpg scan_box=471,131,818,251 size=700x242
2026-12-03 15:00:24 UTC  CROP  P01 P01_c02.jpg scan_box=1172,355,1509,440 size=700x177
2026-12-03 15:00:24 UTC  CROP  P04 P04_c01.jpg scan_box=1215,785,1504,882 size=700x235
2026-12-03 15:00:24 UTC  CROP  P05 P05_c01.jpg scan_box=254,1056,446,1143 size=700x317
2026-12-03 15:00:25 UTC  CROP  P08 P08_c01.jpg scan_box=648,1372,1000,1485 size=700x225
2026-12-03 15:00:25 UTC  CROP  P09 P09_c01.jpg scan_box=1035,1351,1211,1453 size=700x406
2026-12-03 15:00:25 UTC  CROP  P10 P10_c01.jpg scan_box=1202,1359,1584,1455 size=700x176
2026-12-03 15:00:25 UTC  CROP  P11 P11_c01.jpg scan_box=214,1488,505,1597 size=700x262
2026-12-03 15:00:25 UTC  CROP  P12 P12_c01.jpg scan_box=412,1471,703,1569 size=700x236
2026-12-03 15:00:25 UTC  CROP  P14 P14_c01.jpg scan_box=673,1556,1135,1681 size=700x189
2026-12-03 15:00:26 UTC  CROP  P15 P15_c01.jpg scan_box=202,1693,552,1828 size=700x270
2026-12-03 15:00:26 UTC  CROP  P16 P16_c01.jpg scan_box=556,1692,844,1781 size=700x216
2026-12-03 15:00:26 UTC  CROP  P17 P17_c01.jpg scan_box=892,1653,1190,1765 size=700x263
2026-12-03 15:00:26 UTC  CROP  P18 P18_c01.jpg scan_box=1042,1733,1348,1855 size=700x279
2026-12-03 15:00:26 UTC  CROP  P19 P19_c01.jpg scan_box=1507,1707,1640,1805 size=700x516
2026-12-03 15:00:26 UTC  CROP  P20 P20_c01.jpg scan_box=965,1801,1145,1875 size=700x288
2026-12-03 15:00:27 UTC  CROP  P24 P24_c01.jpg scan_box=1033,2003,1267,2079 size=700x227
2026-12-03 15:00:27 UTC  CROP  P25 P25_c01.jpg scan_box=29,899,240,1113 size=690x700 on=G02
2026-12-03 15:01:30 UTC  READINGS  places=19 letters=38 seen_sha256=a80620ead267334d6d69f665a3b763d824f82b0014a65c2269b0d0f8d7324f5d
2026-12-03 15:02:38 UTC  CROP  P01 P01_c03.jpg scan_box=1015,136,1157,229 size=700x458
2026-12-03 15:02:39 UTC  CROP  P01 P01_c04.jpg scan_box=1257,147,1363,232 size=700x561
2026-12-03 15:02:39 UTC  CROP  P25 P25_c02.jpg scan_box=54,1016,229,1113 size=700x388 on=G02
2026-12-03 15:04:28 UTC  APPLY  places=19 changed=3 page_sha256=9b2c0ce7b25f2a633e19fcfc34f316cb3b12d6b5aae6f28821cf4628f12cf8bd answers_sha256=a68890a83e947f2f2ba9b473b6f73cb02a4ac303164c87bc1ad6f727caf20f8a unknown_commands=0
2026-12-03 15:04:28 UTC  DONE  all conditions hold
```
