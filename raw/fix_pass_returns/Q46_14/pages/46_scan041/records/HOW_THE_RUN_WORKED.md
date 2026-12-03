# How the run worked: Q46_14_46_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_14_46_041

Page: cote 46, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:49 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 20:41:59 UTC  CROP  P01 P01_c01.jpg scan_box=121,35,260,176 size=690x700
2026-12-03 20:41:59 UTC  CROP  P02 P02_c01.jpg scan_box=252,31,1080,149 size=700x100
2026-12-03 20:41:59 UTC  CROP  P03 P03_c01.jpg scan_box=893,282,1058,381 size=700x420
2026-12-03 20:42:00 UTC  CROP  P04 P04_c01.jpg scan_box=1055,280,1175,376 size=700x560
2026-12-03 20:42:00 UTC  CROP  P06 P06_c01.jpg scan_box=224,629,524,731 size=700x238
2026-12-03 20:42:00 UTC  CROP  P08 P08_c01.jpg scan_box=579,718,769,813 size=700x350
2026-12-03 20:42:00 UTC  CROP  P10 P10_c01.jpg scan_box=517,840,1154,992 size=700x167
2026-12-03 20:42:00 UTC  CROP  P10 P10_c02.jpg scan_box=1103,807,1642,983 size=700x229
2026-12-03 20:42:00 UTC  CROP  P11 P11_c01.jpg scan_box=217,997,622,1133 size=700x235
2026-12-03 20:42:00 UTC  CROP  P12 P12_c01.jpg scan_box=869,1074,1201,1154 size=700x169
2026-12-03 20:42:00 UTC  CROP  P13 P13_c01.jpg scan_box=1344,1167,1472,1225 size=700x317
2026-12-03 20:42:11 UTC  CROP  P02 P02_c02.jpg scan_box=685,45,1081,153 size=700x191
2026-12-03 20:42:11 UTC  CROP  P15 P15_c01.jpg scan_box=1219,1268,1563,1357 size=700x181
2026-12-03 20:42:11 UTC  CROP  P16 P16_c01.jpg scan_box=385,1517,513,1614 size=700x530
2026-12-03 20:42:12 UTC  CROP  P17 P17_c01.jpg scan_box=770,1517,954,1592 size=700x285
2026-12-03 20:42:12 UTC  CROP  P18 P18_c01.jpg scan_box=945,1561,1103,1654 size=700x412
2026-12-03 20:42:12 UTC  CROP  P19 P19_c01.jpg scan_box=1510,1544,1638,1644 size=700x547
2026-12-03 20:42:12 UTC  CROP  P21 P21_c01.jpg scan_box=985,1848,1178,1969 size=700x439
2026-12-03 20:42:12 UTC  CROP  P22 P22_c01.jpg scan_box=1337,1760,1659,1935 size=700x380
2026-12-03 20:42:12 UTC  CROP  P23 P23_c01.jpg scan_box=249,2009,703,2096 size=700x134
2026-12-03 20:42:12 UTC  CROP  P24 P24_c01.jpg scan_box=811,1981,901,2060 size=700x614
2026-12-03 20:42:12 UTC  CROP  P25 P25_c01.jpg scan_box=958,2023,1660,2140 size=700x117
2026-12-03 20:42:12 UTC  CROP  P26 P26_c01.jpg scan_box=11,1045,217,1731 size=210x700
2026-12-03 20:42:12 UTC  CROP  P26 P26_c02.jpg scan_box=7,524,217,1175 size=226x700
2026-12-03 20:42:35 UTC  READINGS  places=21 letters=42 seen_sha256=1ef916de6fb0e6867951bb7b26945a855f24a673b72e988419cef50119b10652
2026-12-03 20:43:08 UTC  APPLY  places=21 changed=5 page_sha256=dee1a2b738582180776aac686c87d760fd5e4aa7fe24902d515bfab19067afda answers_sha256=0d4bf0289ac4ebf4daaf1be2d8a432fe4a694760c2652a78da15822ecce74306 unknown_commands=0
2026-12-03 20:43:08 UTC  DONE  all conditions hold
2026-12-03 20:48:09 UTC  DONE  all conditions hold
```
