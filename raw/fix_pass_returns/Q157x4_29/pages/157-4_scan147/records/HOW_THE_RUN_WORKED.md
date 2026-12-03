# How the run worked: Q157x4_29_157-4_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_29_157-4_147

Page: cote 157-4, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:44 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=37
2026-12-03 15:38:19 UTC  CROP  P10 P10_c01.jpg scan_box=352,911,560,983 size=700x242
2026-12-03 15:38:19 UTC  CROP  P12 P12_c01.jpg scan_box=710,949,840,1035 size=700x463
2026-12-03 15:38:20 UTC  CROP  P18 P18_c01.jpg scan_box=1058,1074,1179,1152 size=700x451
2026-12-03 15:38:20 UTC  CROP  P20 P20_c01.jpg scan_box=1005,1166,1142,1248 size=700x419
2026-12-03 15:38:20 UTC  CROP  P24 P24_c01.jpg scan_box=1440,1278,1622,1351 size=700x281 on=M01
2026-12-03 15:38:21 UTC  CROP  P25 P25_c01.jpg scan_box=1065,1379,1330,1468 size=700x235 on=M01
2026-12-03 15:38:21 UTC  CROP  P26 P26_c01.jpg scan_box=1457,1325,1626,1401 size=700x315 on=M01
2026-12-03 15:38:22 UTC  CROP  P29 P29_c01.jpg scan_box=281,1750,621,1883 size=700x274 on=G04
2026-12-03 15:38:22 UTC  CROP  P31 P31_c01.jpg scan_box=1137,1842,1299,1929 size=700x376
2026-12-03 15:38:22 UTC  CROP  P32 P32_c01.jpg scan_box=440,2074,700,2183 size=700x293
2026-12-03 15:38:23 UTC  CROP  P33 P33_c01.jpg scan_box=1333,2048,1594,2157 size=700x292
2026-12-03 15:38:23 UTC  CROP  P34 P34_c01.jpg scan_box=285,2205,907,2338 size=700x150
2026-12-03 15:38:24 UTC  CROP  P35 P35_c01.jpg scan_box=871,2282,1055,2346 size=700x243
2026-12-03 15:38:24 UTC  CROP  P37 P37_c01.jpg scan_box=1368,2235,1607,2325 size=700x264
2026-12-03 15:38:24 UTC  CROP  P39 P39_c01.jpg scan_box=12,1043,256,1392 size=489x700
2026-12-03 15:38:25 UTC  CROP  X01 X01_c01.jpg scan_box=1173,1280,1409,1368 size=700x261 on=M01
2026-12-03 15:38:25 UTC  CROP  P14 P14_c01.jpg scan_box=454,1031,1018,1141 size=700x137 on=G03
2026-12-03 15:38:25 UTC  CROP  P28 P28_c01.jpg scan_box=921,1555,1417,1708 size=700x216 on=G03
2026-12-03 15:40:02 UTC  READINGS  places=15 letters=15 seen_sha256=e6f76d353226793bb771c93a5cf9ae3037f706a6f1ce1ca1dc10b7cdb6a69306
2026-12-03 15:44:58 UTC  APPLY  places=15 changed=14 page_sha256=5f4660c0c525f5cb631df573e0709eabe571cbf8676a62c7aa32d3989d55b7f3 answers_sha256=c3cc8e9f5037a0936d5fa141d1e2be397c0f0b9e87c03049484f0402700cdbe4 unknown_commands=1
2026-12-03 15:44:58 UTC  DONE  all conditions hold
2026-12-03 15:46:09 UTC  APPLY  places=15 changed=14 page_sha256=80b622254963265742673265ebbc2c441d371aa3eb1a0fdaa09b1344431f9d81 answers_sha256=b2e67116eed66bdb617f958afe9785f7c796551c68c2f296f41a780ea217a6f5 unknown_commands=0
2026-12-03 15:46:09 UTC  DONE  all conditions hold
2026-12-03 15:54:19 UTC  APPLY  places=15 changed=14 page_sha256=80b622254963265742673265ebbc2c441d371aa3eb1a0fdaa09b1344431f9d81 answers_sha256=b4480d70e211f71443eaaddf94d069385d129da7e59c4e1b360cb631f62bc30d unknown_commands=0
2026-12-03 15:54:19 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```
