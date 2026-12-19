# X-Sphere design review

The [challenge brief](robotics_challenge.pdf#page=3) calls for a ten-week
lab demonstration in a representative built environment. One robot must
carry at least 100 g and operate in at least two of three domains (land,
water and air). The [clarifications](questions.pdf) specify one consolidated
load (Q15). The final report must cover performance, limitations and next steps.

Keep the [parts workbook](Multi-Terrain%20Spherical%20Robot%20-%20Master%20BOM%20%26%20Component%20Catalog.xlsx)
and the [X-Sphere proposal](proposal_X_sphere.pdf) separate. The workbook's
100 g threshold applies to the entire small robot. For X-Sphere, 100 g
is the planned payload alone.

## Decisions to record before sign-off

| Item | Evidence and open decision |
| --- | --- |
| Funding | The request on PDF page 2, the sum of the five cost categories and the sum of the five milestones all give £52,180 excluding VAT. Section 6.1 says £55,180. Confirm the £3,000 difference before approving the budget. |
| Week 6 | Section 5.2 specifies 60 seconds of contained hover. Section 4.2 calls for five minutes that same week. Confirm whether the shorter test is an interim milestone and record each duration separately. |
| Volume | Section 1.2 quotes 0.0088 m³ and 210 mm across. A 210 mm cube occupies 0.009261 m³. Both figures fall below 0.01 m³. Record all three stowed dimensions and the volume calculation. |

## Evidence for each trial

- Assign a trial ID and record the hardware revision, battery state and raw data location.
- Log dry mass, payload mass and wet mass after 60 seconds of drainage.
  Compare loaded wet mass with the proposal's strict under-1,000 g target
  (§4.2). Subtract the payload when reporting against the challenge's
  desirable under-1 kg target (Q3).
- Record elapsed time by mode and the combined total (Q21). Keep failed
  and assisted attempts in the record. For each transition, §4.2 calls for
  at least four unassisted successes in five consecutive attempts.
