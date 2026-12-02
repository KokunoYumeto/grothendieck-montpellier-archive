# How the run worked: Q119_12_119_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_12_119_156

Page: cote 119, scan 156. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:19 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=28
2026-12-02 19:32:48 UTC  CROP  P01 P01_c01.jpg scan_box=374,90,449,166 size=691x700
2026-12-02 19:32:49 UTC  CROP  P02 P02_c01.jpg scan_box=554,88,632,169 size=674x700
2026-12-02 19:32:50 UTC  CROP  P02 P02_c02.jpg scan_box=1034,94,1109,157 size=700x588
2026-12-02 19:32:51 UTC  CROP  P03 P03_c01.jpg scan_box=747,295,851,355 size=700x404 on=G01
2026-12-02 19:32:52 UTC  CROP  P05 P05_c01.jpg scan_box=1004,226,1149,323 size=700x468 on=G01
2026-12-02 19:32:53 UTC  CROP  P06 P06_c01.jpg scan_box=1094,286,1222,343 size=700x312 on=G01
2026-12-02 19:32:54 UTC  CROP  P07 P07_c01.jpg scan_box=859,405,1014,448 size=700x194 on=G01
2026-12-02 19:32:54 UTC  CROP  P08 P08_c01.jpg scan_box=859,401,1015,446 size=700x202 on=G02
2026-12-02 19:32:55 UTC  CROP  P11 P11_c01.jpg scan_box=1089,586,1165,678 size=578x700
2026-12-02 19:32:56 UTC  CROP  P14 P14_c01.jpg scan_box=676,732,964,801 size=700x168
2026-12-02 19:32:56 UTC  CROP  P15 P15_c01.jpg scan_box=1115,720,1181,794 size=624x700
2026-12-02 19:32:57 UTC  CROP  P17 P17_c01.jpg scan_box=502,850,665,952 size=700x438
2026-12-02 19:32:58 UTC  CROP  P17 P17_c02.jpg scan_box=1120,836,1377,918 size=700x223
2026-12-02 19:32:59 UTC  CROP  P18 P18_c01.jpg scan_box=1166,909,1615,1010 size=700x157
2026-12-02 19:32:59 UTC  CROP  P19 P19_c01.jpg scan_box=654,1058,1093,1154 size=700x153
2026-12-02 19:33:00 UTC  CROP  P21 P21_c01.jpg scan_box=969,1184,1273,1321 size=700x315
2026-12-02 19:33:01 UTC  CROP  P22 P22_c01.jpg scan_box=1280,1454,1590,1567 size=700x255
2026-12-02 19:33:02 UTC  CROP  P23 P23_c01.jpg scan_box=791,1587,1231,1670 size=700x132
2026-12-02 19:33:02 UTC  CROP  P24 P24_c01.jpg scan_box=979,1685,1165,1821 size=700x512
2026-12-02 19:33:03 UTC  CROP  P28 P28_c01.jpg scan_box=1304,1930,1421,2042 size=700x670
2026-12-02 19:33:04 UTC  CROP  P29 P29_c01.jpg scan_box=684,2070,854,2149 size=700x325
2026-12-02 19:33:04 UTC  CROP  P30 P30_c01.jpg scan_box=1006,2149,1106,2214 size=700x455 on=G04
2026-12-02 19:33:05 UTC  CROP  P32 P32_c01.jpg scan_box=810,2259,915,2322 size=700x420
2026-12-02 19:33:06 UTC  CROP  P33 P33_c01.jpg scan_box=582,2296,827,2346 size=700x143
2026-12-02 19:33:07 UTC  CROP  P34 P34_c01.jpg scan_box=858,2293,1209,2346 size=700x106
2026-12-02 19:33:08 UTC  CROP  P39 P39_c01.jpg scan_box=40,1895,515,2190 size=700x435
2026-12-02 19:33:08 UTC  CROP  P39 P39_c02.jpg scan_box=33,2071,525,2350 size=700x397
2026-12-02 19:34:33 UTC  READINGS  places=28 letters=52 seen_sha256=c2f29e37755ba9522a9aad28d54070c6c4085a67942d52b6d5b8b37eb532eb5d
2026-12-02 19:36:17 UTC  CROP  P14 P14_c02.jpg scan_box=464,735,619,816 size=700x366
2026-12-02 19:36:19 UTC  CROP  P17 P17_c03.jpg scan_box=746,834,1073,931 size=700x208
2026-12-02 19:36:20 UTC  CROP  X01 X01_c01.jpg scan_box=1195,2262,1506,2322 size=700x135 on=G05
2026-12-02 19:36:21 UTC  CROP  P35 P35_c01.jpg scan_box=1364,196,1628,332 size=700x361 on=G01
2026-12-02 19:38:22 UTC  APPLY  places=28 changed=12 page_sha256=8cc51aea0959d1f7bfa0805f7356b8c7a2e4c0362e463ef0f790b13cab0ec37f answers_sha256=d86e7e7c6c870ae2d667958fabc468b14147563d92e26434cca90050291034b6 unknown_commands=0
2026-12-02 19:38:22 UTC  DONE  all conditions hold
```
