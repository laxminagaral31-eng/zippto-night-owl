# Zippto Night Owl - Final Report

## Answers
1. Clean delivered orders: 319394
2. Net GMV: Bengaluru 3,23,66,589.84 | Mumbai 2,93,72,372.42 | Gurugram 1,71,52,475.89 | Hyderabad 1,69,42,759.58
3. Night share: 16.89% (29565 / 175041)
4. AOV: Day Rs 575.36, Night Rs 475.10
5. On-time: Day 66.57%, Night 80.30%
6. Contribution/order: Day +Rs 97.19, Night -Rs 20.99
7. Worst city: Hyderabad -Rs 51.38/order. Bengaluru -Rs 1.40/order
8. Night repeat rate: 85.81%
9. Refund rate: Day 1.65%, Night 3.72%
10. Duplicates removed: 1133
11. UTC rows converted to IST: 102224
12. Free delivery lift: +14.87% night orders per user

## Cleaning
- Removed duplicates and test orders
- Standardised city names: BLR/Bangalore to Bengaluru, Bombay to Mumbai, Gurgaon to Gurugram, Hyd to Hyderabad
- Converted UTC timestamps to IST (+5:30)
- Night defined as 00:00-04:00 IST, launch from 2026-09-28

## Decision
Night Owl is loss-making at Rs 20.99 loss per night order.
Bengaluru is near break-even, Hyderabad and Gurugram drag losses.
Night orders are smaller, refund rate is double, but on-time is better.
Free delivery lifts night orders by 14.87%, but does not fix profit.

## Recommendation
Keep night in Bengaluru and Mumbai.
Reduce or close Hyderabad and Gurugram night stores, or raise night delivery fee / minimum order.
