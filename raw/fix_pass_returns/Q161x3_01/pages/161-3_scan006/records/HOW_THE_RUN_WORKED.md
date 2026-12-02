# How the run worked: Q161x3_01_161-3_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_01_161-3_006

Page: cote 161-3, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 7 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:54 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=35
2026-12-02 09:22:37 UTC  CROP  P01 P01_c01.jpg scan_box=593,149,956,245 size=700x185
2026-12-02 09:22:37 UTC  CROP  P02 P02_c01.jpg scan_box=1227,255,1651,318 size=700x104
2026-12-02 09:22:37 UTC  CROP  P04 P04_c01.jpg scan_box=219,370,560,446 size=700x156
2026-12-02 09:22:37 UTC  CROP  P05 P05_c01.jpg scan_box=876,439,1125,512 size=700x205
2026-12-02 09:22:37 UTC  CROP  P06 P06_c01.jpg scan_box=496,578,918,686 size=700x179
2026-12-02 09:22:37 UTC  CROP  P07 P07_c01.jpg scan_box=799,739,996,799 size=700x213
2026-12-02 09:22:38 UTC  CROP  P08 P08_c01.jpg scan_box=534,792,857,855 size=700x137
2026-12-02 09:22:38 UTC  CROP  P11 P11_c01.jpg scan_box=493,924,891,1000 size=700x134
2026-12-02 09:22:38 UTC  CROP  P13 P13_c01.jpg scan_box=464,999,1105,1065 size=700x72
2026-12-02 09:22:38 UTC  CROP  P14 P14_c01.jpg scan_box=535,1065,1208,1133 size=700x71
2026-12-02 09:22:38 UTC  CROP  P16 P16_c01.jpg scan_box=255,1208,315,1284 size=553x700
2026-12-02 09:22:38 UTC  CROP  P17 P17_c01.jpg scan_box=311,1196,727,1294 size=700x165
2026-12-02 09:22:39 UTC  CROP  P18 P18_c01.jpg scan_box=831,1201,1035,1265 size=700x220
2026-12-02 09:22:39 UTC  CROP  P19 P19_c01.jpg scan_box=1118,1204,1261,1258 size=700x264
2026-12-02 09:22:39 UTC  CROP  P20 P20_c01.jpg scan_box=1283,1200,1710,1282 size=700x134
2026-12-02 09:22:39 UTC  CROP  P20 P20_c02.jpg scan_box=324,1278,700,1358 size=700x149
2026-12-02 09:22:39 UTC  CROP  P23 P23_c01.jpg scan_box=1425,1278,1702,1337 size=700x149
2026-12-02 09:22:39 UTC  CROP  P25 P25_c01.jpg scan_box=533,1353,675,1408 size=700x271
2026-12-02 09:22:39 UTC  CROP  P28 P28_c01.jpg scan_box=289,1416,341,1474 size=628x700
2026-12-02 09:22:39 UTC  CROP  P29 P29_c01.jpg scan_box=297,1542,468,1601 size=700x242
2026-12-02 09:22:40 UTC  CROP  P31 P31_c01.jpg scan_box=1372,1533,1586,1592 size=700x193
2026-12-02 09:22:40 UTC  CROP  P32 P32_c01.jpg scan_box=1010,1608,1204,1675 size=700x242
2026-12-02 09:22:40 UTC  CROP  P33 P33_c01.jpg scan_box=695,1754,752,1804 size=700x614
2026-12-02 09:22:40 UTC  CROP  P34 P34_c01.jpg scan_box=658,1946,996,2041 size=700x197
2026-12-02 09:22:40 UTC  CROP  P35 P35_c01.jpg scan_box=418,2107,546,2157 size=700x273
2026-12-02 09:22:40 UTC  CROP  X01 X01_c01.jpg scan_box=1167,796,1562,847 size=700x90 on=G03
2026-12-02 09:22:41 UTC  CROP  X02 X02_c01.jpg scan_box=427,865,668,925 size=700x174 on=G03
2026-12-02 09:23:41 UTC  READINGS  places=25 letters=49 seen_sha256=9dcf98acb6a77e734112b4f2378422a498cd7047d3eaac8ec65588fee5986c33
2026-12-02 09:25:07 UTC  CROP  P27 P27_c01.jpg scan_box=980,1340,1631,1404 size=700x69
2026-12-02 09:25:08 UTC  CROP  X03 X03_c01.jpg scan_box=654,1612,910,1682 size=700x191 on=G05
2026-12-02 09:25:08 UTC  CROP  X04 X04_c01.jpg scan_box=631,1681,882,1743 size=700x173 on=G05
2026-12-02 09:25:08 UTC  CROP  X05 X05_c01.jpg scan_box=646,1817,900,1875 size=700x160 on=G05
2026-12-02 09:25:08 UTC  CROP  X06 X06_c01.jpg scan_box=1017,2092,1168,2157 size=700x301 on=G06
2026-12-02 09:27:52 UTC  APPLY-STOPPED  out/extra.tsv, row 4: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:30:31 UTC  APPLY  places=25 changed=17 page_sha256=f82f7f7c6e7c1d171ea78573f6c4a7b44f946680d1466b36ec84e3a72e467bd1 answers_sha256=10fddd43dc15dfe92c3ac971ad36c2163be44b2e0afa57aa3e430b2daa04899d unknown_commands=0
2026-12-02 09:30:31 UTC  DONE  all conditions hold
2026-12-02 09:42:43 UTC  DONE  all conditions hold
2026-12-02 09:46:16 UTC  DONE  all conditions hold
```
