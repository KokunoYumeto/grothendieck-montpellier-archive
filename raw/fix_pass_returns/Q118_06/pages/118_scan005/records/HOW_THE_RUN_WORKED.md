# How the run worked: Q118_06_118_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_06_118_005

Page: cote 118, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 10:08:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: P11 (none (M02 x1.00)), P18 (none (M02 x1.00)).

## The log

```
2026-12-02 09:21:02 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=5
2026-12-02 09:23:29 UTC  CROP  P01 P01_c01.jpg scan_box=543,21,764,115 size=700x298
2026-12-02 09:23:29 UTC  CROP  P02 P02_c01.jpg scan_box=582,161,709,218 size=700x314
2026-12-02 09:23:29 UTC  CROP  P03 P03_c01.jpg scan_box=530,206,710,256 size=700x194
2026-12-02 09:23:30 UTC  CROP  P04 P04_c01.jpg scan_box=684,768,963,956 size=700x472
2026-12-02 09:23:30 UTC  CROP  P04 P04_c02.jpg scan_box=948,882,1281,992 size=700x231
2026-12-02 09:23:30 UTC  CROP  P05 P05_c01.jpg scan_box=382,1897,590,2070 size=700x582
2026-12-02 09:23:30 UTC  CROP  P05 P05_c02.jpg scan_box=607,1696,818,1813 size=700x388
2026-12-02 09:24:10 UTC  CROP  P09 P09_c01.jpg scan_box=24,248,571,388 size=700x179 on=G02
2026-12-02 09:24:11 UTC  CROP  P10 P10_c01.jpg scan_box=35,393,436,719 size=700x569 on=G02
2026-12-02 09:24:11 UTC  CROP  P14 P14_c01.jpg scan_box=32,837,570,996 size=700x207 on=G03
2026-12-02 09:24:11 UTC  CROP  P15 P15_c01.jpg scan_box=37,992,563,1129 size=700x182 on=G03
2026-12-02 09:24:11 UTC  CROP  P16 P16_c01.jpg scan_box=1035,1123,1433,1303 size=700x317 on=G03
2026-12-02 09:24:11 UTC  CROP  X01 X01_c01.jpg scan_box=19,1398,460,1652 size=700x403 on=G03
2026-12-02 09:25:59 UTC  CROP  P06 P06_c01.jpg scan_box=383,246,623,453 size=700x604 on=G02
2026-12-02 09:26:00 UTC  CROP  P12 P12_c01.jpg scan_box=1404,734,1676,878 size=700x371 on=page.jpg
2026-12-02 09:26:00 UTC  CROP  P13 P13_c01.jpg scan_box=1372,874,1676,1082 size=700x479 on=page.jpg
2026-12-02 09:27:51 UTC  READINGS  places=18 letters=35 seen_sha256=beea37ed466c74d9fed12d06503b55d3dae2f3aecad61ba31c280a926a321fe5
2026-12-02 09:31:17 UTC  CROP  P05 P05_c03.jpg scan_box=614,1270,793,1443 size=700x677
2026-12-02 09:31:17 UTC  CROP  P08 P08_c01.jpg scan_box=1437,18,1666,119 size=700x309 on=G01
2026-12-02 09:31:17 UTC  CROP  P10 P10_c02.jpg scan_box=378,252,586,457 size=700x690 on=G02
2026-12-02 09:31:18 UTC  CROP  P16 P16_c02.jpg scan_box=1351,1171,1542,1229 size=700x213 on=G03
2026-12-02 09:31:18 UTC  CROP  X02 X02_c01.jpg scan_box=547,87,733,169 size=700x309 on=G01
2026-12-02 09:35:28 UTC  APPLY  places=18 changed=15 page_sha256=f2c8e9fc57f9a25ad75834c228b46548d768c9499910cfea5da88d7436e732f0 answers_sha256=8c74b8d5f86c66218d0811d39cecda013598d91b99fcd60361b6d23806f5252e unknown_commands=1
2026-12-02 09:35:28 UTC  DONE  all conditions hold
2026-12-02 10:07:32 UTC  APPLY  places=18 changed=15 page_sha256=03dcbf323063a0a8bd5aa8e2817a6b2385361d1f5ea1057378beb01c439add0b answers_sha256=1a93bb566147c14f85aa9aa958d7b12647a1dcd00191b7ceec0f61e340bb80c0 unknown_commands=0
2026-12-02 10:07:32 UTC  DONE  all conditions hold
2026-12-02 10:08:40 UTC  DONE  all conditions hold
```
