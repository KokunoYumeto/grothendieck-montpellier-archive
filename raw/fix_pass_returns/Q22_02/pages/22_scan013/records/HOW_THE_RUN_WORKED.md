# How the run worked: Q22_02_22_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_02_22_013

Page: cote 22, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:39 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=34
2026-12-02 11:45:59 UTC  CROP  P01 P01_c01.jpg scan_box=240,230,301,286 size=700x643
2026-12-02 11:45:59 UTC  CROP  P03 P03_c01.jpg scan_box=1072,198,1400,280 size=700x175
2026-12-02 11:46:00 UTC  CROP  P04 P04_c01.jpg scan_box=676,305,835,354 size=700x216
2026-12-02 11:46:00 UTC  CROP  P07 P07_c01.jpg scan_box=418,752,467,820 size=504x700
2026-12-02 11:46:00 UTC  CROP  P09 P09_c01.jpg scan_box=892,831,1324,887 size=700x91
2026-12-02 11:46:00 UTC  CROP  P11 P11_c01.jpg scan_box=870,883,956,948 size=700x529
2026-12-02 11:46:01 UTC  CROP  P12 P12_c01.jpg scan_box=1223,881,1389,946 size=700x274
2026-12-02 11:46:01 UTC  CROP  P14 P14_c01.jpg scan_box=1133,932,1301,1026 size=700x392
2026-12-02 11:46:01 UTC  CROP  P15 P15_c01.jpg scan_box=989,1000,1168,1074 size=700x289
2026-12-02 11:46:01 UTC  CROP  P15 P15_c02.jpg scan_box=1209,1014,1628,1077 size=700x105
2026-12-02 11:46:02 UTC  CROP  P16 P16_c01.jpg scan_box=1183,1196,1236,1257 size=608x700
2026-12-02 11:46:02 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1268,1395,1327 size=605x700
2026-12-02 11:46:02 UTC  CROP  P19 P19_c01.jpg scan_box=424,1423,469,1490 size=470x700
2026-12-02 11:46:02 UTC  CROP  P20 P20_c01.jpg scan_box=912,1428,1114,1490 size=700x215
2026-12-02 11:46:03 UTC  CROP  P24 P24_c01.jpg scan_box=692,1542,1008,1627 size=700x188
2026-12-02 11:46:03 UTC  CROP  P27 P27_c01.jpg scan_box=1164,1601,1526,1672 size=700x137
2026-12-02 11:46:03 UTC  CROP  P29 P29_c01.jpg scan_box=747,1715,1467,1777 size=700x60
2026-12-02 11:46:03 UTC  CROP  P34 P34_c01.jpg scan_box=921,1995,994,2060 size=700x623
2026-12-02 11:46:03 UTC  CROP  X01 X01_c01.jpg scan_box=306,1927,609,1979 size=700x120 on=G06
2026-12-02 11:47:31 UTC  READINGS  places=19 letters=36 seen_sha256=981414cbb57c9feb753c04e09c2de18b88886eaab476ac761d7fc10f633eaad0
2026-12-02 11:49:03 UTC  CROP  X01 X01_c02.jpg scan_box=894,834,1058,885 size=700x218 on=G02
2026-12-02 11:50:29 UTC  APPLY  places=19 changed=11 page_sha256=8c8eadd749f1e4e9b9f6051df10fa932bb7017b49d516607df9c01e9bf90030b answers_sha256=c585859b657d0cdd272e3f753ee5b389157388d8e05421dc7889f1f5e893226b unknown_commands=0
2026-12-02 11:50:29 UTC  DONE  all conditions hold
2026-12-02 12:08:12 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  DONE  all conditions hold
```
