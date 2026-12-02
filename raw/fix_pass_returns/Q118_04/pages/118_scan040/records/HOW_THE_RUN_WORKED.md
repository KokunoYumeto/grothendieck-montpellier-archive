# How the run worked: Q118_04_118_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_04_118_040

Page: cote 118, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 20:08:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: X01 (none (G02 x0.53)).

## The log

```
2026-12-02 19:44:41 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=20
2026-12-02 19:46:10 UTC  CROP  P02 P02_c01.jpg scan_box=256,194,1022,350 size=700x143
2026-12-02 19:46:10 UTC  CROP  P03 P03_c01.jpg scan_box=272,762,502,858 size=700x292
2026-12-02 19:46:11 UTC  CROP  P04 P04_c01.jpg scan_box=647,770,1339,957 size=700x189
2026-12-02 19:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=599,1254,1062,1418 size=700x248
2026-12-02 19:46:12 UTC  CROP  P07 P07_c01.jpg scan_box=256,1413,1438,1541 size=700x76 on=G03
2026-12-02 19:46:13 UTC  CROP  P08 P08_c01.jpg scan_box=574,1491,1067,1624 size=700x189 on=G03
2026-12-02 19:46:14 UTC  CROP  P10 P10_c01.jpg scan_box=663,1693,1174,1859 size=700x227 on=G03
2026-12-02 19:46:14 UTC  CROP  P12 P12_c01.jpg scan_box=256,2025,650,2176 size=700x268 on=G03
2026-12-02 19:46:15 UTC  CROP  P16 P16_c01.jpg scan_box=1033,2199,1262,2321 size=700x373 on=G03
2026-12-02 19:46:15 UTC  CROP  P18 P18_c01.jpg scan_box=2234,264,2658,365 size=700x167 on=G01
2026-12-02 19:46:16 UTC  CROP  P20 P20_c01.jpg scan_box=2963,393,3455,539 size=700x208 on=G01
2026-12-02 19:46:16 UTC  CROP  P20 P20_c02.jpg scan_box=2262,589,2814,750 size=700x204 on=G02
2026-12-02 19:46:16 UTC  CROP  P20 P20_c03.jpg scan_box=2303,838,2878,974 size=700x166 on=G02
2026-12-02 19:46:17 UTC  CROP  P20 P20_c04.jpg scan_box=2309,1473,2737,1782 size=700x505 on=G03
2026-12-02 19:46:17 UTC  CROP  P20 P20_c05.jpg scan_box=2843,1473,3416,1787 size=700x384 on=G03
2026-12-02 19:46:18 UTC  CROP  P21 P21_c01.jpg scan_box=1350,975,1812,1245 size=700x409 on=G02
2026-12-02 19:46:18 UTC  CROP  P23 P23_c01.jpg scan_box=779,2297,1420,2474 size=700x193 on=G03
2026-12-02 19:46:19 UTC  CROP  P23 P23_c02.jpg scan_box=1352,2271,1762,2484 size=700x364 on=G03
2026-12-02 19:46:20 UTC  CROP  P24 P24_c01.jpg scan_box=1785,1594,2239,1826 size=700x358 on=G03
2026-12-02 19:47:14 UTC  CROP  P20 P20_c06.jpg scan_box=2016,1797,2690,2020 size=700x232 on=G03
2026-12-02 19:47:15 UTC  CROP  P20 P20_c07.jpg scan_box=1827,2030,2325,2381 size=700x493 on=G03
2026-12-02 19:48:13 UTC  READINGS  places=16 letters=32 seen_sha256=bdf8f837802eba186d526489e42b96e7477a79df24b8c8848ab36518b90db15d
2026-12-02 19:51:41 UTC  CROP  X02 X02_c01.jpg scan_box=256,2033,632,2178 size=700x270 on=G03
2026-12-02 19:53:16 UTC  APPLY-STOPPED  rows P20 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:53:37 UTC  APPLY  places=16 changed=12 page_sha256=f3499f3b83e7471487a53e31b5093d11eb75f406fb52fe3887d01df1a98e1b4d answers_sha256=93f91e4581f164b4f6223607a8d3c99d36d455d506c06edb6a169b2be02b7afa unknown_commands=4
2026-12-02 19:53:37 UTC  DONE  all conditions hold
2026-12-02 19:54:45 UTC  APPLY  places=16 changed=12 page_sha256=36a4ac64ac1d35599c9885b76c60f5293f950d6441a16289bca68d22230395e4 answers_sha256=902d43f3c8df61cc5864e93b013bca3dedabaee81c8cb27232e7e995a5d54a68 unknown_commands=0
2026-12-02 19:54:46 UTC  DONE  all conditions hold
2026-12-02 20:08:03 UTC  APPLY  places=16 changed=12 page_sha256=36a4ac64ac1d35599c9885b76c60f5293f950d6441a16289bca68d22230395e4 answers_sha256=8f3c62d55d41cb1b5f69e5e8de25aaf0ecbf18e4ba8596400c91a455b5e9c27a unknown_commands=0
2026-12-02 20:08:03 UTC  DONE  all conditions hold
```
