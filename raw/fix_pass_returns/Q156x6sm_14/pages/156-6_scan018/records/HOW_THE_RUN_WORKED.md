# How the run worked: Q156x6sm_14_156-6_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6sm_14_156-6_018

Page: cote 156-6, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:47 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-02 15:39:02 UTC  CROP  P01 P01_c01.jpg scan_box=836,412,1055,509 size=700x310
2026-12-02 15:39:02 UTC  CROP  P02 P02_c01.jpg scan_box=246,692,812,796 size=700x129
2026-12-02 15:39:02 UTC  CROP  P03 P03_c01.jpg scan_box=672,823,822,899 size=700x355
2026-12-02 15:39:02 UTC  CROP  P04 P04_c01.jpg scan_box=806,897,941,984 size=700x451
2026-12-02 15:39:03 UTC  CROP  P05 P05_c01.jpg scan_box=479,1737,612,1844 size=700x563
2026-12-02 15:39:03 UTC  CROP  P06 P06_c01.jpg scan_box=750,1752,991,1829 size=700x224
2026-12-02 15:39:03 UTC  CROP  P07 P07_c01.jpg scan_box=1041,1703,1122,1812 size=520x700
2026-12-02 15:39:03 UTC  CROP  P08 P08_c01.jpg scan_box=1431,1836,1618,1917 size=700x303
2026-12-02 15:39:03 UTC  CROP  P09 P09_c01.jpg scan_box=979,2123,1224,2228 size=700x300
2026-12-02 15:39:03 UTC  CROP  P09 P09_c02.jpg scan_box=1317,2184,1472,2264 size=700x361
2026-12-02 15:40:30 UTC  CROP  P09 P09_c03.jpg scan_box=1124,2253,1542,2347 size=700x157
2026-12-02 15:42:28 UTC  READINGS  places=9 letters=11 seen_sha256=5481f2eb714aa9f79087089e7b98aeebb1f637343549c6d2502edd723b793e3e
2026-12-02 15:47:48 UTC  APPLY  places=9 changed=8 page_sha256=580b6ce260050a41ebe5329545fd5eb180a1262638ad66144d9fa3971f6d799e answers_sha256=b3dfc5e0588897ba3c1e058af5ba202648032a4b7915ce63fbbce596cf0ec892 unknown_commands=0
2026-12-02 15:47:48 UTC  DONE  all conditions hold
```
