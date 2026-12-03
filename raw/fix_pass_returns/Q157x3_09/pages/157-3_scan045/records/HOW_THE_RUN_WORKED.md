# How the run worked: Q157x3_09_157-3_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_09_157-3_045

Page: cote 157-3, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:20 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=27
2026-12-03 20:11:31 UTC  CROP  P03 P03_c01.jpg scan_box=1376,106,1604,190 size=700x258
2026-12-03 20:11:31 UTC  CROP  P04 P04_c01.jpg scan_box=346,190,435,291 size=617x700
2026-12-03 20:11:31 UTC  CROP  P05 P05_c01.jpg scan_box=633,182,1152,287 size=700x142
2026-12-03 20:11:31 UTC  CROP  P07 P07_c01.jpg scan_box=362,289,498,366 size=700x396
2026-12-03 20:11:31 UTC  CROP  P12 P12_c01.jpg scan_box=530,497,1179,606 size=700x118
2026-12-03 20:11:31 UTC  CROP  P13 P13_c01.jpg scan_box=485,669,862,832 size=700x303
2026-12-03 20:11:31 UTC  CROP  P13 P13_c02.jpg scan_box=858,615,1485,767 size=700x170
2026-12-03 20:11:31 UTC  CROP  P14 P14_c01.jpg scan_box=781,770,1254,916 size=700x216
2026-12-03 20:11:31 UTC  CROP  P21 P21_c01.jpg scan_box=609,1677,726,1813 size=602x700
2026-12-03 20:11:32 UTC  CROP  X01 X01_c01.jpg scan_box=677,1457,1480,1600 size=700x125 on=G03
2026-12-03 20:11:32 UTC  CROP  P22 P22_c01.jpg scan_box=342,2058,618,2180 size=700x309
2026-12-03 20:11:47 UTC  READINGS  places=8 letters=8 seen_sha256=39bf3022418dadf2011dd9ab363008c4674b4f9bda4e920ae4a2f3318f0e2416
2026-12-03 20:11:54 UTC  CROP  X02 X02_c01.jpg scan_box=242,2065,642,2167 size=700x178 on=G04
2026-12-03 20:11:54 UTC  CROP  X03 X03_c01.jpg scan_box=593,1860,1060,1982 size=700x183 on=G04
2026-12-03 20:11:54 UTC  CROP  X04 X04_c01.jpg scan_box=750,2024,1103,2139 size=700x228 on=G04
2026-12-03 20:12:28 UTC  APPLY  places=8 changed=9 page_sha256=25a1ade2bb27dc6f7d95f0ddc2931c3368fd925bbc7e4b78e4a92904f6468b0f answers_sha256=03eba612e87ac1f509a835511c297cbe20d91353e276c6925d8ceb3a29b08f6e unknown_commands=0
2026-12-03 20:12:28 UTC  DONE  all conditions hold
2026-12-03 20:12:39 UTC  DONE  all conditions hold
2026-12-03 20:13:59 UTC  DONE  all conditions hold
```
