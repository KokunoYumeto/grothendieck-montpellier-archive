# How the run worked: Q157x5_22_157-5_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_22_157-5_111

Page: cote 157-5, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:59 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-03 16:09:44 UTC  CROP  P01 P01_c01.jpg scan_box=987,302,1102,411 size=700x663
2026-12-03 16:09:44 UTC  CROP  P02 P02_c01.jpg scan_box=1047,377,1239,478 size=700x368
2026-12-03 16:09:44 UTC  CROP  P03 P03_c01.jpg scan_box=1061,725,1230,824 size=700x410
2026-12-03 16:09:45 UTC  CROP  P05 P05_c01.jpg scan_box=298,982,530,1068 size=700x259
2026-12-03 16:09:45 UTC  CROP  P06 P06_c01.jpg scan_box=704,1104,873,1202 size=700x406
2026-12-03 16:09:45 UTC  CROP  P07 P07_c01.jpg scan_box=895,1256,1004,1335 size=700x507
2026-12-03 16:09:45 UTC  CROP  P09 P09_c01.jpg scan_box=1017,1352,1328,1478 size=700x284
2026-12-03 16:09:45 UTC  CROP  P10 P10_c01.jpg scan_box=1287,1512,1592,1631 size=700x273
2026-12-03 16:09:46 UTC  CROP  P10 P10_c02.jpg scan_box=261,1634,606,1809 size=700x355
2026-12-03 16:09:46 UTC  CROP  P11 P11_c01.jpg scan_box=890,2071,1109,2156 size=700x272
2026-12-03 16:09:46 UTC  CROP  P12 P12_c01.jpg scan_box=28,152,457,793 size=468x700 on=G01
2026-12-03 16:10:25 UTC  READINGS  places=10 letters=10 seen_sha256=fcf715d391b2dedfea716fa8c76a9543db516e1075a16e69466b423b0de03859
2026-12-03 16:11:21 UTC  CROP  P05 P05_c02.jpg scan_box=806,914,932,1004 size=700x500
2026-12-03 16:11:21 UTC  CROP  P07 P07_c02.jpg scan_box=1467,1006,1644,1104 size=700x388
2026-12-03 16:11:21 UTC  CROP  P11 P11_c02.jpg scan_box=1350,1981,1578,2111 size=700x399
2026-12-03 16:13:07 UTC  APPLY  places=10 changed=9 page_sha256=1e54c887f9c93d4f50cafa8eff33ea9cddf9fe1008a60edf8d6d1dab3d0a0ac7 answers_sha256=63963ed4e43d2ca5debff6424d0df24c0bcc4c805163b91e57337ffd5a5e9793 unknown_commands=0
2026-12-03 16:13:07 UTC  DONE  all conditions hold
2026-12-03 16:29:51 UTC  DONE  all conditions hold
```
