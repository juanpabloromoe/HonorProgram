# Article card 3: Petropoulos et al. (2022)
*Forecasting: theory and practice.* International Journal of Forecasting 38(3), 705–871.
Sections read: forecast evaluation (§2.12 *Evaluation, validation, and calibration*) and forecasting for inventory decisions (§3.2.3 *Forecasting for inventories*, with §2.8 *Methods for intermittent demand*).

**1. What problem do they attack?**
It is a large review written by dozens of forecasting researchers, meant as an encyclopedia of the field. In the sections read: how forecasts should be evaluated, and how forecasting should be done when the forecast feeds an inventory decision.

**2. With what data?**
None of its own. It summarises the published research and the results of forecasting competitions (M3, M4, M5) and company studies.

**3. What did they do?**
On evaluation, the review explains that the right error measure depends on how the forecast will be used. It goes through the common measures and their problems: scale-dependent measures (MAE, RMSE) cannot be averaged across series of different sizes, and MAPE is undefined when actual demand is zero and treats over- and under-forecasts differently. It covers scaled measures, measures for prediction intervals and full probability forecasts (scoring rules such as the quantile/pinball loss), statistical tests, benchmarks and out-of-sample validation. It also says forecasts can be judged by measures tied to their use, such as total cost or service level. On inventories, it argues that what matters is the effect of the forecast on stock decisions (service level achieved, stock held, cost), and that safety stock depends on the distribution of forecast errors, not only their average size.

**4. What is missing from the work?**
- Being a review, it states that accuracy and inventory performance can disagree but does not measure how often or how much in a concrete data set.
- There is no worked rule for when choosing a model by a statistical error measure leads to a different stock decision than choosing it by cost.

**5. What would I ask the authors?**
For a perishable product where running out costs much more than leftovers, should a company stop reporting symmetric measures like MAE and MAPE altogether and evaluate forecasts only with a quantile loss set at the product's critical ratio, and how often would that change which forecasting method it picks?
