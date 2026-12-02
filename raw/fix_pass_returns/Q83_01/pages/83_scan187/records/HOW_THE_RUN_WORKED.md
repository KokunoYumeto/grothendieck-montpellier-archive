# How the run worked: Q83_01_83_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_01_83_187

Page: cote 83, scan 187. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:12 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-02 19:33:29 UTC  CROP  P03 P03_c01.jpg scan_box=306,247,824,368 size=700x164
2026-12-02 19:33:30 UTC  CROP  P03 P03_c02.jpg scan_box=860,218,1614,297 size=700x73
2026-12-02 19:33:32 UTC  CROP  P04 P04_c01.jpg scan_box=956,350,1133,505 size=700x613
2026-12-02 19:33:32 UTC  CROP  P07 P07_c01.jpg scan_box=530,751,997,887 size=700x204
2026-12-02 19:33:33 UTC  CROP  P07 P07_c02.jpg scan_box=960,701,1472,890 size=700x258
2026-12-02 19:33:34 UTC  CROP  P07 P07_c03.jpg scan_box=1440,814,1674,969 size=700x464
2026-12-02 19:33:36 UTC  CROP  P07 P07_c04.jpg scan_box=585,873,1116,936 size=700x83
2026-12-02 19:33:37 UTC  CROP  P07 P07_c05.jpg scan_box=803,913,1435,972 size=700x65
2026-12-02 19:33:38 UTC  CROP  P08 P08_c01.jpg scan_box=579,1324,851,1420 size=700x247
2026-12-02 19:33:39 UTC  CROP  P10 P10_c01.jpg scan_box=265,1430,478,1514 size=700x276
2026-12-02 19:33:40 UTC  CROP  P14 P14_c01.jpg scan_box=688,1618,1025,1701 size=700x172
2026-12-02 19:33:41 UTC  CROP  P15 P15_c01.jpg scan_box=764,1703,959,1786 size=700x298
2026-12-02 19:35:14 UTC  READINGS  places=10 letters=20 seen_sha256=944756d1fcbb8ec094421904d6bed04a8e4e6553a552cc51ffebf13d4c3a2622
2026-12-02 19:36:32 UTC  CROP  X01 X01_c01.jpg scan_box=1157,1296,1358,1396 size=700x348 on=G03
2026-12-02 19:37:46 UTC  APPLY  places=10 changed=2 page_sha256=a7d9f5f997ba59a25684df36ce7abce314bbe55a9582fb89849e21a8d6bdf079 answers_sha256=5dc3a585e79ff1f2cefb917c65c31096fc229cbf001361ca5b60e980f7b493db unknown_commands=0
2026-12-02 19:37:46 UTC  DONE  all conditions hold
```
