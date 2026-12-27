# Part C Findings — Regression, Improvement Priorities and Model Limitations

## (a) Three operational fixes and priority order

The regression model estimates potential minutes saved by three improvements over the four-week period.

### 1. Evening-peak rider capacity

Estimated minutes saved: 7,017.7456 minutes.

Calculation:
2.5454 × 2,757 = 7,017.7456 minutes (using the unrounded coefficient in the code).

This addresses the evening bottleneck. Part B shows evening on-time performance of 54.23%, compared with 91.22% in the morning. Andheri Evening achieved only 8.26%, while Koramangala Evening achieved 30.58%.

The proposed action is to increase rider capacity during evening peak periods.

### 2. Reduce average delivery radius by 0.5 km

Estimated minutes saved: 9,028.5037 minutes.

Calculation:
2.0674 × 0.5 × 8,734 = 9,028.5037 minutes (using the unrounded coefficient in the code).

This addresses the positive association between delivery distance and delivery time. Operations should review delivery zones, store allocation and unnecessarily long routes.

### 3. Improve Fruits and Vegetables picking

Estimated minutes saved: 2,960.5123 minutes.

Calculation:
1.5656 × 1,891 = 2,960.5123 minutes (using the unrounded coefficient in the code).

Part B shows that Fruits and Vegetables had the lowest category on-time rate at 62.82%. Possible improvements include better item organisation, staff training, picking workflows and stock checks.

### Difference between estimated savings and recommended priority

The pure minutes-saved ranking is:

1. Shorter delivery radius: 9,028.5037 minutes.
2. Evening-peak capacity: 7,017.7456 minutes.
3. Fruits and Vegetables picking: 2,960.5123 minutes.

The recommended operational priority is:

1. Evening-peak rider capacity.
2. Reduce average delivery radius by 0.5 km.
3. Improve Fruits and Vegetables picking.

Evening capacity is recommended first despite ranking second in estimated savings because the evening on-time rate is only 54.23%, with particularly severe bottlenecks in Andheri and Koramangala. This is an urgent service-level problem. Delivery-radius reduction remains the highest model-estimated opportunity and should be investigated in parallel where practical.

These are model-based estimates, not guaranteed real-world savings.

## (b) Full model versus final model

The full model includes items, distance, evening peak, Fruits and Vegetables, and riders per open order.

Its R-squared is 0.6792. The evening-peak coefficient is +2.7852, while the riders coefficient is +0.2662.

The positive riders coefficient may appear counterintuitive because more rider availability might be expected to reduce delivery time. However, riders per open order and evening peak have a correlation of -0.9607. They carry highly overlapping information, which can make individual regression coefficients unstable or misleading.

The final model drops riders per open order and retains four predictors: items, distance, evening peak and Fruits and Vegetables.

The final model R-squared is 0.6790. The difference is:

0.6792 - 0.6790 = 0.0002.

The final model retains almost the same explanatory power while being simpler and easier to interpret.

Final model coefficients:

- Intercept: 2.4396
- Items: +0.3472
- Distance: +2.0674
- Evening peak: +2.5454
- Fruits and Vegetables: +1.5656

These coefficients represent adjusted associations, not proof of causation.

## (c) What the model misses — cluster residuals

Residual means actual delivery time minus predicted delivery time. A positive residual means actual delivery took longer than predicted.

Andheri has the highest mean residual at +0.9345 minutes. It is the only cluster above the +0.5-minute threshold and is therefore flagged.

Other cluster residuals:

- Koramangala: +0.3145 minutes
- Whitefield: +0.1895 minutes
- Powai: -0.4657 minutes
- HSR Layout: -0.4916 minutes
- Thane: -0.4986 minutes

The Andheri residual suggests that the model does not fully explain delivery delays in that cluster. Possible missing factors include local traffic, road conditions, store preparation times, rider availability or operational differences.

These are possible lurking variables, not proven explanations. Residual analysis identifies where the model falls short, not why.

## (d) Randomised A/B experiment for the first recommended fix

The first recommended operational fix is adding rider capacity during evening peak periods.

### Experiment design

What is randomised?

Randomly assign comparable store-evening shifts or store-day blocks to control and treatment groups. Randomise within comparable locations and operating periods where possible.

Control group:

Existing evening rider capacity continues unchanged.

Treatment group:

Additional rider capacity is provided during evening peak periods.

Primary metric:

On-time delivery percentage for eligible evening orders.

Average delivery time can be monitored as a secondary metric.

Null hypothesis (H0):

Adding evening rider capacity does not improve the on-time delivery percentage compared with existing capacity.

Alternative hypothesis (H1):

Adding evening rider capacity improves the on-time delivery percentage compared with existing capacity.

Significance level:

Alpha = 0.05.

After a pre-defined experiment period and sufficient order collection, compare the treatment and control groups. If the result is statistically significant in the expected direction, the operations team can consider expanding the intervention.

### Caveat: correlation is not causation

The regression model identifies associations between delivery time and the selected predictors. It cannot prove that adding riders will independently reduce delivery time. Traffic, store preparation delays and order complexity may also influence delivery performance.

A properly randomised A/B experiment helps estimate the causal effect of additional rider capacity, provided the experiment is implemented consistently and spillover between treatment and control groups is controlled.

## Conclusion

The analysis recommends addressing the severe evening-peak bottleneck first, while investigating delivery-radius reduction for its larger model-estimated savings. Fruits and Vegetables picking is the third improvement opportunity. The residual analysis also identifies Andheri as a cluster requiring further operational investigation.
