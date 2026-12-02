# How the run worked: Q158_03_158_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_03_158_015

Page: cote 158, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:27 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=22
2026-12-02 11:55:21 UTC  CROP  P01 P01_c01.jpg scan_box=1431,106,1674,227 size=700x349
2026-12-02 11:55:22 UTC  CROP  P03 P03_c01.jpg scan_box=1083,229,1423,346 size=700x241
2026-12-02 11:55:22 UTC  CROP  P04 P04_c01.jpg scan_box=134,371,347,485 size=700x375
2026-12-02 11:55:22 UTC  CROP  P04 P04_c02.jpg scan_box=461,481,1008,615 size=700x171
2026-12-02 11:55:22 UTC  CROP  P04 P04_c03.jpg scan_box=742,349,919,471 size=700x482
2026-12-02 11:55:22 UTC  CROP  P05 P05_c01.jpg scan_box=1246,574,1334,666 size=670x700
2026-12-02 11:55:22 UTC  CROP  P08 P08_c01.jpg scan_box=466,709,730,813 size=700x276
2026-12-02 11:55:23 UTC  CROP  P09 P09_c01.jpg scan_box=1343,673,1603,770 size=700x261
2026-12-02 11:55:23 UTC  CROP  P10 P10_c01.jpg scan_box=206,844,547,967 size=700x252
2026-12-02 11:55:23 UTC  CROP  P11 P11_c01.jpg scan_box=724,804,833,907 size=700x661
2026-12-02 11:55:23 UTC  CROP  P12 P12_c01.jpg scan_box=1204,789,1561,880 size=700x178
2026-12-02 11:55:24 UTC  CROP  P14 P14_c01.jpg scan_box=633,924,947,1069 size=700x323
2026-12-02 11:55:24 UTC  CROP  P16 P16_c01.jpg scan_box=676,1250,934,1332 size=700x222
2026-12-02 11:55:24 UTC  CROP  P20 P20_c01.jpg scan_box=169,2177,353,2257 size=700x304
2026-12-02 11:55:24 UTC  CROP  P21 P21_c01.jpg scan_box=1257,2065,1419,2161 size=700x415
2026-12-02 11:55:24 UTC  CROP  P22 P22_c01.jpg scan_box=626,2229,728,2324 size=700x652
2026-12-02 11:57:29 UTC  READINGS  places=16 letters=32 seen_sha256=f4d44eebb6c0b83b16bbd40348109a90faea1df263cd6702163cad2d1163d29c
2026-12-02 12:00:03 UTC  CROP  X01 X01_c01.jpg scan_box=1303,1044,1640,1190 size=700x303 on=G02
2026-12-02 12:00:03 UTC  CROP  P17 P17_c01.jpg scan_box=1100,1316,1456,1429 size=700x222
2026-12-02 12:00:04 UTC  CROP  P21 P21_c02.jpg scan_box=1328,2037,1403,2122 size=618x700
2026-12-02 12:02:42 UTC  APPLY  places=16 changed=9 page_sha256=ccdae491d4c1bd9c0bcfaa005c79b7fd6de6ffffd2694b026309ccad93239ea3 answers_sha256=6fdc67d73b412dee131a65d87b726b4a0b32ee25117def6d8d0fb5d988232c63 unknown_commands=0
2026-12-02 12:02:42 UTC  DONE  all conditions hold
2026-12-02 12:44:42 UTC  DONE  all conditions hold
```
