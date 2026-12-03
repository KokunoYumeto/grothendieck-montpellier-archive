# How the run worked: Q157x2_39_157-2_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_39_157-2_195

Page: cote 157-2, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:10 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 20:41:27 UTC  CROP  P01 P01_c01.jpg scan_box=520,143,1227,278 size=700x134
2026-12-03 20:41:27 UTC  CROP  P05 P05_c01.jpg scan_box=394,413,636,505 size=700x266
2026-12-03 20:41:27 UTC  CROP  P07 P07_c01.jpg scan_box=551,583,1006,721 size=700x212
2026-12-03 20:41:27 UTC  CROP  P07 P07_c02.jpg scan_box=1002,519,1528,686 size=700x222
2026-12-03 20:41:27 UTC  CROP  P08 P08_c01.jpg scan_box=514,785,995,956 size=700x249
2026-12-03 20:41:27 UTC  CROP  P08 P08_c02.jpg scan_box=996,737,1579,890 size=700x184
2026-12-03 20:41:28 UTC  CROP  P11 P11_c01.jpg scan_box=278,1159,443,1293 size=700x568
2026-12-03 20:41:28 UTC  CROP  P15 P15_c01.jpg scan_box=574,1501,1236,1638 size=700x145
2026-12-03 20:41:28 UTC  CROP  P17 P17_c01.jpg scan_box=926,1579,1543,1836 size=700x292
2026-12-03 20:41:28 UTC  CROP  P18 P18_c01.jpg scan_box=411,1882,818,2114 size=700x399 on=G04
2026-12-03 20:41:28 UTC  CROP  P18 P18_c02.jpg scan_box=767,1860,1216,2080 size=700x343
2026-12-03 20:41:28 UTC  CROP  P21 P21_c01.jpg scan_box=1376,2033,1558,2124 size=700x350
2026-12-03 20:41:28 UTC  CROP  P23 P23_c01.jpg scan_box=23,1578,475,2169 size=535x700 on=page.jpg
2026-12-03 20:41:28 UTC  CROP  P23 P23_c02.jpg scan_box=231,1195,795,1782 size=673x700 on=page.jpg
2026-12-03 20:43:25 UTC  READINGS  places=10 letters=10 seen_sha256=9f506b5b83e5787002fda3bc4f876625814cebbf3a554f572f249e442d5ff881
2026-12-03 20:44:11 UTC  APPLY  places=10 changed=6 page_sha256=ac66eaba1dd78011033eff1f92337aefad12b47567199f51c150610339b55ab7 answers_sha256=b2f13d82784aeea7839a823afc3ef33799e3a808c59ccb934e00912ca452bcdd unknown_commands=0
2026-12-03 20:44:11 UTC  DONE  all conditions hold
2026-12-03 20:47:39 UTC  DONE  all conditions hold
```
