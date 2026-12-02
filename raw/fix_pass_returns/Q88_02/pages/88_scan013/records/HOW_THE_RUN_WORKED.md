# How the run worked: Q88_02_88_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_02_88_013

Page: cote 88, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:28 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=27
2026-12-02 12:05:04 UTC  CROP  P02 P02_c01.jpg scan_box=235,215,396,291 size=700x330
2026-12-02 12:05:05 UTC  CROP  P03 P03_c01.jpg scan_box=1114,239,1203,297 size=700x456
2026-12-02 12:05:05 UTC  CROP  P04 P04_c01.jpg scan_box=1143,325,1558,419 size=700x159
2026-12-02 12:05:05 UTC  CROP  P05 P05_c01.jpg scan_box=417,631,563,701 size=700x336
2026-12-02 12:05:06 UTC  CROP  P06 P06_c01.jpg scan_box=567,817,669,912 size=700x652
2026-12-02 12:05:06 UTC  CROP  P08 P08_c01.jpg scan_box=1385,831,1624,905 size=700x217
2026-12-02 12:05:06 UTC  CROP  P09 P09_c01.jpg scan_box=478,927,721,1003 size=700x219
2026-12-02 12:05:06 UTC  CROP  P13 P13_c01.jpg scan_box=405,1328,601,1411 size=700x296
2026-12-02 12:05:07 UTC  CROP  P14 P14_c01.jpg scan_box=775,1325,977,1411 size=700x298
2026-12-02 12:05:07 UTC  CROP  P15 P15_c01.jpg scan_box=1002,1315,1187,1399 size=700x318
2026-12-02 12:05:07 UTC  CROP  P16 P16_c01.jpg scan_box=688,1441,863,1508 size=700x268
2026-12-02 12:05:07 UTC  CROP  P17 P17_c01.jpg scan_box=1040,1436,1246,1504 size=700x231
2026-12-02 12:05:07 UTC  CROP  P19 P19_c01.jpg scan_box=1229,1553,1520,1638 size=700x204
2026-12-02 12:05:08 UTC  CROP  P20 P20_c01.jpg scan_box=1157,1616,1585,1739 size=700x201
2026-12-02 12:05:08 UTC  CROP  P20 P20_c02.jpg scan_box=1261,1710,1643,1871 size=700x295
2026-12-02 12:05:08 UTC  CROP  P21 P21_c01.jpg scan_box=256,1924,861,2014 size=700x104
2026-12-02 12:05:08 UTC  CROP  P22 P22_c01.jpg scan_box=1138,1935,1397,2010 size=700x203
2026-12-02 12:05:09 UTC  CROP  P23 P23_c01.jpg scan_box=1475,1995,1616,2064 size=700x343
2026-12-02 12:05:09 UTC  CROP  P25 P25_c01.jpg scan_box=282,2216,401,2293 size=700x453
2026-12-02 12:05:09 UTC  CROP  P26 P26_c01.jpg scan_box=461,2213,622,2287 size=700x322
2026-12-02 12:05:09 UTC  CROP  P27 P27_c01.jpg scan_box=510,2279,604,2341 size=700x462
2026-12-02 12:06:21 UTC  CROP  P20 P20_c03.jpg scan_box=244,1797,399,1884 size=700x393
2026-12-02 12:06:21 UTC  CROP  X01 X01_c01.jpg scan_box=926,831,1281,928 size=700x191 on=G03
2026-12-02 12:07:18 UTC  READINGS  places=22 letters=44 seen_sha256=a72fefa96f743745f7d0679ba61ac2f03518eae523e9aa0c8c9c5d5d3b2bd378
2026-12-02 12:09:26 UTC  CROP  X02 X02_c01.jpg scan_box=211,518,611,626 size=700x189 on=page.jpg
2026-12-02 12:13:46 UTC  APPLY  places=22 changed=9 page_sha256=11411b51beaf2b627cc83e5908723b22f6cdafad45408dc62960a9c3e0937ebe answers_sha256=db850e16e00d5897ae06c88dae974058a8fef52ec81bbb9ad0b8876180d9435b unknown_commands=0
2026-12-02 12:13:46 UTC  DONE-NOT-YET  2 missing
2026-12-02 12:15:59 UTC  CROP  X03 X03_c01.jpg scan_box=219,1998,315,2313 size=213x700 on=page.jpg
2026-12-02 12:15:59 UTC  CROP  X04 X04_c01.jpg scan_box=553,1229,912,1307 size=700x152 on=G04
2026-12-02 12:16:31 UTC  APPLY  places=22 changed=9 page_sha256=11411b51beaf2b627cc83e5908723b22f6cdafad45408dc62960a9c3e0937ebe answers_sha256=db850e16e00d5897ae06c88dae974058a8fef52ec81bbb9ad0b8876180d9435b unknown_commands=0
2026-12-02 12:16:31 UTC  DONE  all conditions hold
2026-12-02 12:18:25 UTC  APPLY  places=22 changed=9 page_sha256=11411b51beaf2b627cc83e5908723b22f6cdafad45408dc62960a9c3e0937ebe answers_sha256=db850e16e00d5897ae06c88dae974058a8fef52ec81bbb9ad0b8876180d9435b unknown_commands=0
2026-12-02 12:18:25 UTC  DONE  all conditions hold
2026-12-02 12:18:58 UTC  DONE  all conditions hold
```
