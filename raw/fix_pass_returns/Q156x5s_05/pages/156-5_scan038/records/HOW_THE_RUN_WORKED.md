# How the run worked: Q156x5s_05_156-5_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_05_156-5_038

Page: cote 156-5, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:51 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=28
2026-12-02 15:52:37 UTC  CROP  P02 P02_c01.jpg scan_box=1309,74,1493,140 size=700x251
2026-12-02 15:52:37 UTC  CROP  P05 P05_c01.jpg scan_box=1140,311,1478,416 size=700x217
2026-12-02 15:52:37 UTC  CROP  P08 P08_c01.jpg scan_box=1127,463,1305,570 size=700x421
2026-12-02 15:52:38 UTC  CROP  P09 P09_c01.jpg scan_box=275,579,474,674 size=700x334
2026-12-02 15:52:38 UTC  CROP  P10 P10_c01.jpg scan_box=1084,542,1370,634 size=700x225
2026-12-02 15:52:38 UTC  CROP  P11 P11_c01.jpg scan_box=946,652,1379,751 size=700x160
2026-12-02 15:52:38 UTC  CROP  P12 P12_c01.jpg scan_box=1431,735,1629,834 size=700x350
2026-12-02 15:52:38 UTC  CROP  P13 P13_c01.jpg scan_box=1218,813,1398,897 size=700x327
2026-12-02 15:52:38 UTC  CROP  P14 P14_c01.jpg scan_box=271,938,1649,1016 size=700x40
2026-12-02 15:52:38 UTC  CROP  P17 P17_c01.jpg scan_box=730,1363,924,1445 size=700x296
2026-12-02 15:52:39 UTC  CROP  P20 P20_c01.jpg scan_box=415,1549,585,1619 size=700x288
2026-12-02 15:52:39 UTC  CROP  P25 P25_c01.jpg scan_box=1199,2114,1357,2175 size=700x270
2026-12-02 15:52:39 UTC  CROP  P26 P26_c01.jpg scan_box=1268,2178,1509,2249 size=700x206
2026-12-02 15:52:39 UTC  CROP  P27 P27_c01.jpg scan_box=461,2253,649,2325 size=700x268
2026-12-02 15:52:39 UTC  CROP  X01 X01_c01.jpg scan_box=941,648,1023,725 size=700x657 on=G02
2026-12-02 15:52:39 UTC  CROP  X02 X02_c01.jpg scan_box=1019,754,1173,823 size=700x314 on=G02
2026-12-02 15:54:00 UTC  READINGS  places=14 letters=20 seen_sha256=c8c769daf8691c2b3dd937f0fe5b5e87bcbc662b205b3e042a82d204b30f8fdc
2026-12-02 15:54:24 UTC  CROP  X03 X03_c01.jpg scan_box=907,837,1147,922 size=700x248 on=G02
2026-12-02 15:55:56 UTC  APPLY  places=14 changed=7 page_sha256=14ce4651fe56e0703efc9c50b155954292962afa309103a719d96a02fba62f2b answers_sha256=9c47400ce6e7f69ba379a66a139d5721f834aaf309885da37c15e849cd6f8220 unknown_commands=0
2026-12-02 15:55:56 UTC  DONE  all conditions hold
```
