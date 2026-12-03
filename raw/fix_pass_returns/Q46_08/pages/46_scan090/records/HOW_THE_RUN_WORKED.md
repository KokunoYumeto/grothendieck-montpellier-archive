# How the run worked: Q46_08_46_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_08_46_090

Page: cote 46, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:27 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=13
2026-12-03 14:53:36 UTC  CROP  P01 P01_c01.jpg scan_box=1452,281,1576,361 size=700x452
2026-12-03 14:53:36 UTC  CROP  P02 P02_c01.jpg scan_box=1289,373,1460,457 size=700x344
2026-12-03 14:53:37 UTC  CROP  P05 P05_c01.jpg scan_box=784,822,995,915 size=700x309
2026-12-03 14:53:37 UTC  CROP  P05 P05_c02.jpg scan_box=1107,822,1299,906 size=700x306
2026-12-03 14:53:37 UTC  CROP  P07 P07_c01.jpg scan_box=1016,1053,1387,1133 size=700x151
2026-12-03 14:53:37 UTC  CROP  P08 P08_c01.jpg scan_box=1502,1155,1629,1228 size=700x402
2026-12-03 14:53:37 UTC  CROP  P12 P12_c01.jpg scan_box=1006,1685,1259,1779 size=700x260
2026-12-03 14:53:38 UTC  CROP  P12 P12_c02.jpg scan_box=1476,1682,1646,1779 size=700x399
2026-12-03 14:53:38 UTC  CROP  P13 P13_c01.jpg scan_box=960,1881,1147,1969 size=700x329
2026-12-03 14:53:38 UTC  CROP  P04 P04_c01.jpg scan_box=765,665,953,732 size=700x249
2026-12-03 14:55:18 UTC  READINGS  places=7 letters=13 seen_sha256=7a46b10b45bf11071dbf2e58b95879b1d11d50ce0fd67808c7d02e903b8aaff1
2026-12-03 14:56:14 UTC  CROP  P02 P02_c02.jpg scan_box=1500,389,1615,455 size=700x402
2026-12-03 14:58:07 UTC  APPLY  places=7 changed=6 page_sha256=0edb020ed6f2f27ec5c38ce2aea58d0f980c79bfbc3b578ce7efa4e79d8bb2c8 answers_sha256=a1c78a596f956a097d617d7cb6116ce64bf86184a8f71c0246fcaaa8c1879b65 unknown_commands=0
2026-12-03 14:58:07 UTC  DONE  all conditions hold
```
