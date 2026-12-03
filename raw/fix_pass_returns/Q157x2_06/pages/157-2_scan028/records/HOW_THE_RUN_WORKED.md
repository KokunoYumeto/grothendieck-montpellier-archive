# How the run worked: Q157x2_06_157-2_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_06_157-2_028

Page: cote 157-2, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:40 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-03 15:42:52 UTC  CROP  P03 P03_c01.jpg scan_box=953,539,1065,619 size=700x500
2026-12-03 15:42:52 UTC  CROP  P05 P05_c01.jpg scan_box=854,734,980,814 size=700x444
2026-12-03 15:42:52 UTC  CROP  P06 P06_c01.jpg scan_box=1025,907,1266,978 size=700x206
2026-12-03 15:42:53 UTC  CROP  P08 P08_c01.jpg scan_box=1328,963,1518,1050 size=700x321
2026-12-03 15:42:53 UTC  CROP  P11 P11_c01.jpg scan_box=595,1738,678,1800 size=700x523
2026-12-03 15:42:53 UTC  CROP  P12 P12_c01.jpg scan_box=730,1731,855,1792 size=700x342
2026-12-03 15:42:53 UTC  CROP  P13 P13_c01.jpg scan_box=670,1724,786,1782 size=700x350
2026-12-03 15:42:54 UTC  CROP  P14 P14_c01.jpg scan_box=1232,2166,1364,2215 size=700x260
2026-12-03 15:42:54 UTC  CROP  P17 P17_c01.jpg scan_box=975,2240,1043,2287 size=700x484
2026-12-03 15:42:54 UTC  CROP  P18 P18_c01.jpg scan_box=1263,2231,1379,2284 size=700x320
2026-12-03 15:42:54 UTC  CROP  P19 P19_c01.jpg scan_box=851,2268,1030,2345 size=700x301
2026-12-03 15:44:05 UTC  READINGS  places=11 letters=11 seen_sha256=b5699ccb5e914bcb3e703187de3983aafdb46c40589846e9780ccfec419e99f8
2026-12-03 15:46:13 UTC  CROP  P19 P19_c02.jpg scan_box=1047,2262,1185,2337 size=700x380
2026-12-03 15:46:13 UTC  CROP  X01 X01_c01.jpg scan_box=368,1839,1401,1987 size=700x100 on=page.jpg
2026-12-03 15:49:36 UTC  CROP  X02 X02_c01.jpg scan_box=833,1216,1023,1289 size=700x269 on=G03
2026-12-03 15:51:27 UTC  APPLY  places=11 changed=7 page_sha256=b341e143b14900c3bdcdcab4f17a9b82c51b27f46524c2eae0135544f1d514e9 answers_sha256=2088d10c4ae3ec2f1b05fba9c59c6fa6a0decdb45374c04a3871686dbd5cbd74 unknown_commands=0
2026-12-03 15:51:27 UTC  DONE  all conditions hold
```
