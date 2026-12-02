# How the run worked: Q91_08_91_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_08_91_056

Page: cote 91, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:32 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=13
2026-12-02 11:37:48 UTC  CROP  P01 P01_c01.jpg scan_box=1056,76,1377,136 size=700x131
2026-12-02 11:37:48 UTC  CROP  P02 P02_c01.jpg scan_box=730,353,916,415 size=700x233
2026-12-02 11:37:48 UTC  CROP  P03 P03_c01.jpg scan_box=1201,351,1423,425 size=700x233
2026-12-02 11:37:48 UTC  CROP  P04 P04_c01.jpg scan_box=539,526,767,595 size=700x212
2026-12-02 11:37:48 UTC  CROP  P05 P05_c01.jpg scan_box=1258,534,1410,603 size=700x318
2026-12-02 11:37:48 UTC  CROP  P07 P07_c01.jpg scan_box=1161,611,1612,706 size=700x147
2026-12-02 11:37:49 UTC  CROP  P09 P09_c01.jpg scan_box=732,739,982,817 size=700x218
2026-12-02 11:37:49 UTC  CROP  P10 P10_c01.jpg scan_box=962,824,1163,907 size=700x289
2026-12-02 11:37:49 UTC  CROP  P11 P11_c01.jpg scan_box=381,920,526,989 size=700x333
2026-12-02 11:37:49 UTC  CROP  P12 P12_c01.jpg scan_box=854,901,1457,995 size=700x109
2026-12-02 11:37:49 UTC  CROP  P13 P13_c01.jpg scan_box=630,1452,919,1567 size=700x279
2026-12-02 11:37:49 UTC  CROP  P13 P13_c02.jpg scan_box=1053,1745,1614,1857 size=700x140
2026-12-02 11:37:50 UTC  CROP  P14 P14_c01.jpg scan_box=26,362,416,810 size=609x700 on=page.jpg
2026-12-02 11:37:50 UTC  CROP  P15 P15_c01.jpg scan_box=22,1120,419,1293 size=700x305 on=G04
2026-12-02 11:37:50 UTC  CROP  P16 P16_c01.jpg scan_box=19,1594,380,1815 size=700x429 on=G04
2026-12-02 11:39:34 UTC  READINGS  places=15 letters=27 seen_sha256=859e942311ab91fa60e324940f9537c8cd5222f71344fb3e6003487d89fb5d0a
2026-12-02 11:41:13 UTC  CROP  P13 P13_c03.jpg scan_box=475,1536,677,1663 size=700x440
2026-12-02 11:41:13 UTC  CROP  X01 X01_c01.jpg scan_box=557,71,632,116 size=700x420 on=G01
2026-12-02 11:43:13 UTC  APPLY  places=15 changed=5 page_sha256=33dd4dc5af7940a918486521796c1226415768bab88bfecb750bbb29090cf16f answers_sha256=27b12524f1b12bcbea5f16bd4b7f19f6e0a03b87ba59c440efb04d93b9024cb8 unknown_commands=0
2026-12-02 11:43:13 UTC  DONE  all conditions hold
2026-12-02 12:14:56 UTC  DONE  all conditions hold
2026-12-02 12:16:13 UTC  DONE  all conditions hold
```
