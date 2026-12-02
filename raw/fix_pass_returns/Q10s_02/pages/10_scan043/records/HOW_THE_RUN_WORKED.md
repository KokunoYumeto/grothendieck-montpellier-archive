# How the run worked: Q10s_02_10_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_02_10_043

Page: cote 10, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:18 UTC  PLACES  places=5 pictures=6 his=1 placed_by_map=21
2026-12-02 15:59:07 UTC  CROP  P11 P11_c01.jpg scan_box=709,1085,883,1137 size=700x209
2026-12-02 15:59:08 UTC  CROP  P12 P12_c01.jpg scan_box=1430,1088,1615,1140 size=700x197
2026-12-02 15:59:08 UTC  CROP  P19 P19_c01.jpg scan_box=574,1433,744,1508 size=700x309
2026-12-02 15:59:08 UTC  CROP  P19 P19_c02.jpg scan_box=1380,1438,1635,1504 size=700x181
2026-12-02 15:59:08 UTC  CROP  P20 P20_c01.jpg scan_box=860,1504,1011,1577 size=700x338
2026-12-02 15:59:08 UTC  CROP  P21 P21_c01.jpg scan_box=257,1799,530,1852 size=700x136
2026-12-02 15:59:08 UTC  CROP  P21 P21_c02.jpg scan_box=157,1727,443,1792 size=700x159
2026-12-02 16:00:27 UTC  READINGS  places=5 letters=7 seen_sha256=b7991fb0c28a0cbe95bf24887fc4f0e0440979339f8ef6121b9a1522307bb7d6
2026-12-02 16:01:19 UTC  CROP  P21 P21_c03.jpg scan_box=897,1790,1127,1856 size=700x201
2026-12-02 16:02:34 UTC  APPLY  places=5 changed=3 page_sha256=f1247f26509e52213ef5b13674d06260554f60c371db9b32ff92af052692842f answers_sha256=9cf96e8b83180c65db379ac40a3641b7ba12ec40bbad3213fb96794851eb4b7c unknown_commands=0
2026-12-02 16:02:34 UTC  DONE  all conditions hold
```
