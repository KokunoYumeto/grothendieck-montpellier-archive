# How the run worked: Q157x4_51_157-4_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_51_157-4_255

Page: cote 157-4, scan 255. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:38 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=30
2026-12-03 15:29:42 UTC  CROP  P02 P02_c01.jpg scan_box=1030,296,1287,377 size=700x221
2026-12-03 15:29:42 UTC  CROP  P07 P07_c01.jpg scan_box=1409,607,1579,673 size=700x272
2026-12-03 15:29:42 UTC  CROP  P10 P10_c01.jpg scan_box=485,777,738,879 size=700x282
2026-12-03 15:29:42 UTC  CROP  P11 P11_c01.jpg scan_box=831,806,1246,919 size=700x191 on=G01
2026-12-03 15:29:43 UTC  CROP  P13 P13_c01.jpg scan_box=877,1036,1123,1149 size=700x322
2026-12-03 15:29:43 UTC  CROP  P14 P14_c01.jpg scan_box=1273,1006,1457,1118 size=700x426
2026-12-03 15:29:43 UTC  CROP  P17 P17_c01.jpg scan_box=789,1408,910,1487 size=700x457
2026-12-03 15:29:43 UTC  CROP  P18 P18_c01.jpg scan_box=1139,1368,1284,1472 size=700x502
2026-12-03 15:29:44 UTC  CROP  P21 P21_c01.jpg scan_box=705,1472,1295,1598 size=700x149
2026-12-03 15:29:44 UTC  CROP  P23 P23_c01.jpg scan_box=665,1634,800,1713 size=700x410
2026-12-03 15:30:51 UTC  READINGS  places=10 letters=10 seen_sha256=5ee15a79dc55da0412a3be5f14c09b3ff028b45c38cafe7bf83d074c1a49c035
2026-12-03 15:32:53 UTC  CROP  X01 X01_c01.jpg scan_box=968,730,1068,804 size=700x518 on=G01
2026-12-03 15:32:54 UTC  CROP  X02 X02_c01.jpg scan_box=1079,1224,1178,1310 size=700x608 on=G02
2026-12-03 15:32:54 UTC  CROP  X03 X03_c01.jpg scan_box=844,1791,935,1877 size=700x662 on=G02
2026-12-03 15:32:54 UTC  CROP  X04 X04_c01.jpg scan_box=1358,1176,1583,1282 size=700x330 on=G02
2026-12-03 15:32:54 UTC  CROP  X05 X05_c01.jpg scan_box=577,1333,945,1459 size=700x240 on=G02
2026-12-03 15:32:55 UTC  CROP  X06 X06_c01.jpg scan_box=271,1764,408,1846 size=700x419 on=G02
2026-12-03 15:35:02 UTC  APPLY  places=10 changed=12 page_sha256=b0cb0b0d1ff781c5eb841a86fa69b217aea8b86baba799e0795d383f3a82a986 answers_sha256=38ca437a11de419f52c49a3aae79a13d34e5c71a1a46a780f0d7140ce7c3252c unknown_commands=0
2026-12-03 15:35:02 UTC  DONE  all conditions hold
```
