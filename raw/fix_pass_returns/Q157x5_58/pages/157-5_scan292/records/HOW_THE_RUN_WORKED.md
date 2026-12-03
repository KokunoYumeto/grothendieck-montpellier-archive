# How the run worked: Q157x5_58_157-5_292

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_58_157-5_292

Page: cote 157-5, scan 292. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:28 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=48
2026-12-03 15:31:21 UTC  CROP  P01 P01_c01.jpg scan_box=921,75,1163,174 size=700x286
2026-12-03 15:31:22 UTC  CROP  P05 P05_c01.jpg scan_box=626,291,876,391 size=700x280
2026-12-03 15:31:22 UTC  CROP  P08 P08_c01.jpg scan_box=776,376,980,469 size=700x319
2026-12-03 15:31:22 UTC  CROP  P10 P10_c01.jpg scan_box=911,503,1287,580 size=700x143
2026-12-03 15:31:22 UTC  CROP  P13 P13_c01.jpg scan_box=923,541,1545,654 size=700x127
2026-12-03 15:31:22 UTC  CROP  P21 P21_c01.jpg scan_box=636,1043,851,1190 size=700x479
2026-12-03 15:31:23 UTC  CROP  P28 P28_c01.jpg scan_box=406,1478,558,1590 size=700x516
2026-12-03 15:31:23 UTC  CROP  P31 P31_c01.jpg scan_box=514,1511,1014,1655 size=700x202
2026-12-03 15:31:23 UTC  CROP  P33 P33_c01.jpg scan_box=1042,1806,1191,1903 size=700x456
2026-12-03 15:31:23 UTC  CROP  P34 P34_c01.jpg scan_box=1313,1789,1668,1922 size=700x262
2026-12-03 15:31:24 UTC  CROP  P35 P35_c01.jpg scan_box=525,2028,714,2126 size=700x363
2026-12-03 15:31:24 UTC  CROP  P36 P36_c01.jpg scan_box=727,2018,838,2098 size=700x505
2026-12-03 15:31:24 UTC  CROP  P37 P37_c01.jpg scan_box=902,1995,1020,2064 size=700x409
2026-12-03 15:31:24 UTC  CROP  P39 P39_c01.jpg scan_box=1115,1993,1407,2091 size=700x235
2026-12-03 15:31:24 UTC  CROP  P39 P39_c02.jpg scan_box=1400,1950,1661,2044 size=700x252
2026-12-03 15:31:25 UTC  CROP  P41 P41_c01.jpg scan_box=1225,2012,1665,2095 size=700x132
2026-12-03 15:31:25 UTC  CROP  P42 P42_c01.jpg scan_box=432,2220,577,2305 size=700x410
2026-12-03 15:31:25 UTC  CROP  P45 P45_c01.jpg scan_box=504,2250,791,2329 size=700x193
2026-12-03 15:31:25 UTC  CROP  P48 P48_c01.jpg scan_box=1499,2165,1668,2266 size=700x418
2026-12-03 15:33:30 UTC  READINGS  places=18 letters=18 seen_sha256=b7d215d30a768884bfa9c62debdae2eba04c4e20bcfa5e0f33746d00f8cff52d
2026-12-03 15:36:32 UTC  CROP  P41 P41_c02.jpg scan_box=1310,2008,1425,2074 size=700x402
2026-12-03 15:36:33 UTC  CROP  X01 X01_c01.jpg scan_box=284,1659,376,1726 size=700x510 on=G03
2026-12-03 15:38:06 UTC  APPLY  places=18 changed=15 page_sha256=0527f93e5a70ecaffbc9a0f6c25273c377acf3905c775ce5b92f236606a5f3bd answers_sha256=11a9e28029d951d0b6f4cf035ae3fe3f115fb3c06ff283c9bbb1108d752efbfb unknown_commands=0
2026-12-03 15:38:06 UTC  DONE  all conditions hold
2026-12-03 16:01:53 UTC  DONE  all conditions hold
```
