# How the run worked: Q82_04_82_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_04_82_019

Page: cote 82, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 19:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:44:47 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-01 18:45:59 UTC  CROP  P03 P03_c01.jpg scan_box=306,638,484,716 size=700x307
2026-12-01 18:45:59 UTC  CROP  P04 P04_c01.jpg scan_box=509,638,676,714 size=700x319
2026-12-01 18:46:00 UTC  CROP  P05 P05_c01.jpg scan_box=709,639,900,727 size=700x323
2026-12-01 18:46:00 UTC  CROP  P06 P06_c01.jpg scan_box=675,728,801,809 size=700x450
2026-12-01 18:46:01 UTC  CROP  P07 P07_c01.jpg scan_box=285,808,627,917 size=700x223
2026-12-01 18:46:01 UTC  CROP  P08 P08_c01.jpg scan_box=825,796,1066,884 size=700x256
2026-12-01 18:46:02 UTC  CROP  P11 P11_c01.jpg scan_box=513,1299,899,1397 size=700x178
2026-12-01 18:46:02 UTC  CROP  P12 P12_c01.jpg scan_box=303,1393,422,1466 size=700x429
2026-12-01 18:46:03 UTC  CROP  P14 P14_c01.jpg scan_box=1165,1497,1593,1607 size=700x180
2026-12-01 18:46:03 UTC  CROP  P15 P15_c01.jpg scan_box=665,1729,975,1825 size=700x217
2026-12-01 18:46:04 UTC  CROP  P16 P16_c01.jpg scan_box=330,1854,473,1922 size=700x333
2026-12-01 18:46:04 UTC  CROP  P16 P16_c02.jpg scan_box=780,1865,1131,1984 size=700x237
2026-12-01 18:46:05 UTC  CROP  P17 P17_c01.jpg scan_box=1013,2008,1386,2128 size=700x225
2026-12-01 18:46:05 UTC  CROP  P18 P18_c01.jpg scan_box=650,2185,973,2273 size=700x191
2026-12-01 18:46:06 UTC  CROP  P19 P19_c01.jpg scan_box=16,1904,378,2358 size=558x700
2026-12-01 18:46:06 UTC  CROP  P20 P20_c01.jpg scan_box=28,1265,374,1936 size=361x700
2026-12-01 18:46:07 UTC  CROP  P20 P20_c02.jpg scan_box=20,618,370,1301 size=359x700
2026-12-01 18:46:07 UTC  CROP  P20 P20_c03.jpg scan_box=20,16,378,655 size=392x700
2026-12-01 18:49:28 UTC  READINGS  places=15 letters=30 seen_sha256=e9cf5f3baa9fb80b1a67e76e8fe1931e0cda96127ca4f964135e67de5d784e93
2026-12-01 18:49:50 UTC  CROP  P20 P20_c04.jpg scan_box=174,715,263,767 size=700x409 on=G02
2026-12-01 18:51:35 UTC  APPLY  places=15 changed=8 page_sha256=d538532ae63a03172665ebe2db144269bf17ee6aac1fb947493ad2a32c812c22 answers_sha256=479a14353d397e68f241973151531b22cd5a485f178f531bff40e9b1071d9f8d unknown_commands=0
2026-12-01 18:51:36 UTC  DONE  all conditions hold
2026-12-01 19:05:25 UTC  DONE  all conditions hold
```
