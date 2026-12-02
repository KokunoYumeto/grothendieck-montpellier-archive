# How the run worked: Q154_02_154_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_02_154_055

Page: cote 154, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:11 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=31
2026-12-02 09:03:56 UTC  CROP  P01 P01_c01.jpg scan_box=798,113,967,196 size=700x344
2026-12-02 09:03:56 UTC  CROP  P02 P02_c01.jpg scan_box=523,184,763,285 size=700x295
2026-12-02 09:03:56 UTC  CROP  P03 P03_c01.jpg scan_box=799,183,1256,276 size=700x142
2026-12-02 09:03:56 UTC  CROP  P08 P08_c01.jpg scan_box=510,510,941,626 size=700x188 on=G02
2026-12-02 09:03:57 UTC  CROP  P09 P09_c01.jpg scan_box=595,574,712,663 size=700x532 on=G02
2026-12-02 09:03:57 UTC  CROP  P10 P10_c01.jpg scan_box=205,669,735,779 size=700x145 on=G02
2026-12-02 09:03:57 UTC  CROP  P11 P11_c01.jpg scan_box=1188,652,1367,725 size=700x285 on=G02
2026-12-02 09:03:57 UTC  CROP  P15 P15_c01.jpg scan_box=579,1047,841,1168 size=700x323 on=G03
2026-12-02 09:03:58 UTC  CROP  P16 P16_c01.jpg scan_box=918,1024,1184,1153 size=700x339 on=G03
2026-12-02 09:03:58 UTC  CROP  P18 P18_c01.jpg scan_box=895,1110,1229,1265 size=700x325 on=G03
2026-12-02 09:03:58 UTC  CROP  P20 P20_c01.jpg scan_box=170,1772,375,1912 size=700x478 on=G04
2026-12-02 09:03:58 UTC  CROP  P22 P22_c01.jpg scan_box=2548,56,2947,177 size=700x212 on=G01
2026-12-02 09:03:58 UTC  CROP  P24 P24_c01.jpg scan_box=2726,163,2939,254 size=700x299 on=G01
2026-12-02 09:03:59 UTC  CROP  P25 P25_c01.jpg scan_box=2276,323,2600,435 size=700x242 on=G01
2026-12-02 09:03:59 UTC  CROP  P26 P26_c01.jpg scan_box=2004,714,2460,864 size=700x230 on=G03
2026-12-02 09:03:59 UTC  CROP  P27 P27_c01.jpg scan_box=1675,851,1920,963 size=700x320 on=G03
2026-12-02 09:03:59 UTC  CROP  P28 P28_c01.jpg scan_box=1974,1110,2428,1286 size=700x271 on=G03
2026-12-02 09:03:59 UTC  CROP  P31 P31_c01.jpg scan_box=2218,1463,2498,1565 size=700x255
2026-12-02 09:04:53 UTC  CROP  P18 P18_c02.jpg scan_box=1085,1116,1281,1260 size=700x514 on=G03
2026-12-02 09:04:53 UTC  CROP  P28 P28_c02.jpg scan_box=1905,1095,2308,1243 size=700x257 on=G03
2026-12-02 09:05:27 UTC  READINGS  places=18 letters=34 seen_sha256=328bf4d9544117ef031965b5324280ac7e6440f76c48b2e06316908b4373daf1
2026-12-02 09:08:35 UTC  CROP  X01 X01_c01.jpg scan_box=324,734,807,874 size=700x203 on=G02
2026-12-02 09:08:35 UTC  CROP  X02 X02_c01.jpg scan_box=1176,1045,1480,1153 size=700x249 on=G03
2026-12-02 09:08:36 UTC  CROP  X03 X03_c01.jpg scan_box=541,846,921,959 size=700x208 on=G03
2026-12-02 09:08:36 UTC  CROP  X04 X04_c01.jpg scan_box=184,1261,589,1357 size=700x166 on=G04
2026-12-02 09:08:36 UTC  CROP  X05 X05_c01.jpg scan_box=2546,239,2926,341 size=700x188 on=G01
2026-12-02 09:10:36 UTC  CROP  X06 X06_c01.jpg scan_box=351,1888,509,1996 size=700x478 on=G04
2026-12-02 09:12:02 UTC  APPLY  places=18 changed=20 page_sha256=98b432f7fe899d7a007dd7051b08594f188cf37a9a8e8f53265056692a38c0bd answers_sha256=abbe423b30b6d7bf22e0ba5307979553f4343ac65269b2a5511f855e201b924a unknown_commands=0
2026-12-02 09:12:03 UTC  DONE  all conditions hold
2026-12-02 09:12:49 UTC  DONE  all conditions hold
```
