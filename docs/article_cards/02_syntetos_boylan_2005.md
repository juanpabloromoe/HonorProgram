# Article card 2: Syntetos & Boylan (2005)
*The accuracy of intermittent demand estimates.* International Journal of Forecasting 21(2), 303–314.

**1. What problem do they attack?**
Intermittent demand: items that sell sporadically, with many periods of zero demand, such as spare parts. Standard methods handle it badly, the usual specialised method (Croston's) is known to be biased, and the usual accuracy measures break down when demand is often zero. The paper asks which estimator is most accurate for such items and how accuracy should even be measured.

**2. With what data?**
About 3,000 real intermittent demand series from the automotive industry, plus a simulation experiment.

**3. What did they do?**
They compared four estimators: a 13-period simple moving average, simple exponential smoothing, Croston's method, and their own bias-corrected version of Croston's method (now known as the Syntetos-Boylan Approximation, which scales Croston's forecast by a factor of 1 − α/2). They chose accuracy measures that still work with zeros: the mean signed error (bias) and the relative geometric root-mean-square error, summarised as "percentage better" and "percentage best" across series. **Finding:** the new method was the most accurate out of sample, and the relative geometric RMSE behaved well as a measure for intermittent data.

**4. What is missing from the work?**
- It measures forecast accuracy, not inventory performance. It does not show that the more accurate estimator also leads to fewer stockouts or less stock held. (The authors study that question in later work.)
- One industry (automotive parts). There are no perishable items, where leftover stock is lost rather than kept.
- The estimators give a single number per period, but setting a stock level needs the spread of demand as well, especially when most periods are zero.

**5. What would I ask the authors?**
If one estimator is more accurate but does not lower the cost of holding and running out of stock, in what sense is it better, and which accuracy measure would you choose so that "most accurate" and "cheapest" point to the same method?
