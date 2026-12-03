# How the run worked: Q157x5a_15_157-5_602

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_15_157-5_602

Page: cote 157-5, scan 602. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:57 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=24
2026-12-03 15:26:11 UTC  CROP  P01 P01_c01.jpg scan_box=438,99,516,190 size=600x700
2026-12-03 15:26:12 UTC  CROP  P02 P02_c01.jpg scan_box=869,125,1083,181 size=700x183
2026-12-03 15:26:12 UTC  CROP  P04 P04_c01.jpg scan_box=931,264,1326,335 size=700x126
2026-12-03 15:26:12 UTC  CROP  P05 P05_c01.jpg scan_box=281,382,452,472 size=700x368
2026-12-03 15:26:12 UTC  CROP  P06 P06_c01.jpg scan_box=848,327,972,420 size=700x525
2026-12-03 15:26:13 UTC  CROP  P07 P07_c01.jpg scan_box=1479,322,1605,400 size=700x433
2026-12-03 15:26:13 UTC  CROP  P09 P09_c01.jpg scan_box=553,572,684,643 size=700x379
2026-12-03 15:26:13 UTC  CROP  P12 P12_c01.jpg scan_box=267,806,359,887 size=700x616
2026-12-03 15:26:14 UTC  CROP  P13 P13_c01.jpg scan_box=1052,675,1274,790 size=700x363
2026-12-03 15:26:14 UTC  CROP  P14 P14_c01.jpg scan_box=655,839,921,937 size=700x258
2026-12-03 15:26:14 UTC  CROP  P16 P16_c01.jpg scan_box=954,1031,1086,1105 size=700x392
2026-12-03 15:26:14 UTC  CROP  P18 P18_c01.jpg scan_box=512,1560,632,1665 size=700x612
2026-12-03 15:26:15 UTC  CROP  P19 P19_c01.jpg scan_box=1387,1553,1622,1624 size=700x211
2026-12-03 15:26:15 UTC  CROP  P20 P20_c01.jpg scan_box=412,1752,930,1907 size=700x209
2026-12-03 15:26:15 UTC  CROP  P20 P20_c02.jpg scan_box=855,1755,1359,1897 size=700x197
2026-12-03 15:26:15 UTC  CROP  P21 P21_c01.jpg scan_box=1024,1862,1199,1951 size=700x356
2026-12-03 15:26:16 UTC  CROP  P22 P22_c01.jpg scan_box=308,2109,443,2187 size=700x404
2026-12-03 15:27:59 UTC  CROP  P08 P08_c01.jpg scan_box=1283,417,1376,509 size=700x692
2026-12-03 15:28:00 UTC  CROP  P20 P20_c03.jpg scan_box=1025,1808,1310,1867 size=700x145
2026-12-03 15:28:32 UTC  READINGS  places=16 letters=16 seen_sha256=d13299a41cbd6ad3e6fb585055b57f392ba6876b1f4fbddd630a0f0c336a396f
2026-12-03 15:30:50 UTC  CROP  X01 X01_c01.jpg scan_box=908,334,969,411 size=555x700 on=G01
2026-12-03 15:30:51 UTC  CROP  X02 X02_c01.jpg scan_box=477,1103,543,1163 size=700x636 on=G02
2026-12-03 15:32:39 UTC  APPLY  places=16 changed=17 page_sha256=485f79e3d2a60ca87f2fea3286e3898c7b7e9d8f5e2bf9c52b4d57949a90c6be answers_sha256=978666d0a77e055cfb59835aca1e2d6d79f0d474fc45dcde019980a985fe91e0 unknown_commands=0
2026-12-03 15:32:39 UTC  DONE  all conditions hold
2026-12-03 15:51:01 UTC  APPLY  places=16 changed=17 page_sha256=ddc9127c3816e878678f62a4a222c68e1f4ac327e961b5822640771ad941e6a5 answers_sha256=a5afb938adab15f85a69f33e197b528c8701e62d221ca8d7dbea5e9770104f12 unknown_commands=0
2026-12-03 15:51:01 UTC  DONE  all conditions hold
2026-12-03 15:58:47 UTC  DONE  all conditions hold
```
