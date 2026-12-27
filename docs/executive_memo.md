# Executive Memo: Blinkit 10-Minute Delivery SLA

**To:** Delivery Operations Leadership  
**From:** Operations Analytics Team  
**Date:** 27 December 2026  
**Subject:** Priority actions to improve 10-minute delivery performance in Mumbai and Bengaluru

## Problem

The analysis identifies serious weaknesses in Blinkit's 10-minute delivery promise, particularly during evening peak hours. Overall inclusive on-time performance is 77.90% across 8,734 cleaned orders, but performance varies significantly across clusters and time bands.

## Challenge

Andheri Evening is the most severe bottleneck, with only 8.26% on-time delivery across 472 orders. Koramangala Evening achieves 30.58%, while Whitefield Lunch achieves 51.50%. Evening is the weakest time band overall at 54.23% across 2,757 orders.

The analysis also identifies Fruits & Vegetables as the weakest category, with 62.82% on-time delivery across 1,891 orders.

## Resolution and recommended actions

Operations should prioritise three controlled interventions:

1. **Increase evening rider capacity** in Andheri and Koramangala to address the most severe SLA failures.
2. **Test a 0.5 km delivery-radius reduction** in high-delay clusters. The model estimates 9,028.50 delivery minutes saved.
3. **Improve Fruits & Vegetables picking efficiency** through better storage layout, picking routes and peak-hour staffing. Estimated savings are 2,960.51 minutes.

Evening capacity should remain the first operational priority despite the larger estimated savings from radius reduction, because evening SLA performance is particularly poor.

## Risks and ownership

These findings are based on a synthetic four-week dataset, not verified Blinkit production data. Regression and correlation results show associations, not proven causal effects. Estimated savings must be tested against actual delivery records before scaling.

**Owner:** Delivery Operations Manager, supported by the Operations Analytics Team.  
**Next step:** Validate actual SLA performance and launch controlled pilots in the identified bottleneck clusters.
