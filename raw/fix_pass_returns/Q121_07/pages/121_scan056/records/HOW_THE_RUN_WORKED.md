# How the run worked: Q121_07_121_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_07_121_056

Page: cote 121, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:45 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=35
2026-12-02 08:33:10 UTC  CROP  P01 P01_c01.jpg scan_box=523,45,638,92 size=700x286
2026-12-02 08:33:10 UTC  CROP  P02 P02_c01.jpg scan_box=1312,138,1619,199 size=700x139
2026-12-02 08:33:10 UTC  CROP  P04 P04_c01.jpg scan_box=711,241,944,315 size=700x222
2026-12-02 08:33:10 UTC  CROP  P06 P06_c01.jpg scan_box=1221,347,1603,427 size=700x147
2026-12-02 08:33:10 UTC  CROP  P08 P08_c01.jpg scan_box=218,578,468,646 size=700x190
2026-12-02 08:33:11 UTC  CROP  P08 P08_c02.jpg scan_box=1050,579,1283,646 size=700x201
2026-12-02 08:33:11 UTC  CROP  P11 P11_c01.jpg scan_box=174,866,298,933 size=700x378
2026-12-02 08:33:11 UTC  CROP  P12 P12_c01.jpg scan_box=1015,952,1344,1017 size=700x138
2026-12-02 08:33:11 UTC  CROP  P13 P13_c01.jpg scan_box=290,1207,437,1267 size=700x286
2026-12-02 08:33:11 UTC  CROP  P16 P16_c01.jpg scan_box=1288,1271,1676,1326 size=700x99
2026-12-02 08:33:11 UTC  CROP  P17 P17_c01.jpg scan_box=239,1352,388,1430 size=700x366
2026-12-02 08:33:12 UTC  CROP  P18 P18_c01.jpg scan_box=941,1398,1378,1460 size=700x99
2026-12-02 08:33:12 UTC  CROP  P19 P19_c01.jpg scan_box=237,1488,484,1548 size=700x170
2026-12-02 08:33:12 UTC  CROP  P21 P21_c01.jpg scan_box=263,1722,465,1803 size=700x281
2026-12-02 08:33:12 UTC  CROP  P25 P25_c01.jpg scan_box=766,1817,840,1872 size=700x520
2026-12-02 08:33:12 UTC  CROP  P26 P26_c01.jpg scan_box=1259,1807,1607,1889 size=700x165
2026-12-02 08:33:12 UTC  CROP  P27 P27_c01.jpg scan_box=269,1918,400,1973 size=700x294
2026-12-02 08:33:13 UTC  CROP  P33 P33_c01.jpg scan_box=1482,2077,1657,2126 size=700x196
2026-12-02 08:33:13 UTC  CROP  P34 P34_c01.jpg scan_box=447,2164,734,2240 size=700x185
2026-12-02 08:33:13 UTC  CROP  P36 P36_c01.jpg scan_box=12,1656,324,1805 size=700x334 on=page.jpg
2026-12-02 08:34:45 UTC  READINGS  places=19 letters=38 seen_sha256=1a0ab000710726a8610ea0d0b61e33ad271043ee6c90c361dd7aef7f293a415d
2026-12-02 08:35:59 UTC  CROP  X01 X01_c01.jpg scan_box=1163,250,1242,302 size=700x461 on=G01
2026-12-02 08:35:59 UTC  CROP  X02 X02_c01.jpg scan_box=1372,243,1621,332 size=700x250 on=G01
2026-12-02 08:35:59 UTC  CROP  X03 X03_c01.jpg scan_box=282,2176,352,2241 size=700x650 on=G06
2026-12-02 08:37:20 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:37:46 UTC  APPLY  places=19 changed=14 page_sha256=e487f4497168df7261dd186b01d42d89db66017f88d7982da6cd3ab3528e95d9 answers_sha256=73e545d4ec76d433c7bdbb3eb85599ef05d0f2de1f72825f13554793cdab629c unknown_commands=0
2026-12-02 08:37:46 UTC  DONE  all conditions hold
2026-12-02 09:07:26 UTC  DONE  all conditions hold
```
