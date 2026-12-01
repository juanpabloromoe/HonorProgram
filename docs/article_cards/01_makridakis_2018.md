# Article card 1: Makridakis, Spiliotis & Assimakopoulos (2018)
*Statistical and Machine Learning forecasting methods: Concerns and ways forward.* PLoS ONE 13(3): e0194889.

**1. What problem do they attack?**
Machine learning (ML) methods were being promoted as better forecasters than statistical methods, but the evidence was thin: claims rested on a few series (sometimes one), mostly one-step-ahead forecasts, and usually no simple benchmark. The authors ask whether ML methods actually forecast more accurately than standard statistical methods, at which horizons, and at what computational cost.

**2. With what data?**
1,045 monthly series from the M3 Competition (business, industry, macro and demographic data), each 81 to 126 months long. The last 18 months of each series are held out, so forecasts are evaluated at horizons of 1 to 18 months.

**3. What did they do?**
They compared 8 statistical methods (Naive 2, simple exponential smoothing, Holt, damped trend, a combination of those three, Theta, automatic ARIMA, automatic ETS) against 10 ML methods (MLP, Bayesian neural network, RBF, GRNN, k-nearest neighbours, CART, support vector regression, Gaussian processes, RNN, LSTM). Accuracy was measured with sMAPE and MASE, plus computing time relative to Naive. They also tested how preprocessing (Box-Cox transform, deseasonalizing, detrending) changes the ML results. **Finding:** the statistical methods were more accurate on both measures and at every horizon, and the ML methods needed far more computation. Several ML methods did not beat the seasonally adjusted naive benchmark (Naive 2), and how well a model fitted the past said little about how well it forecast.

**4. What is missing from the work?**
- Only monthly, fairly short, often aggregated series, and each ML model is trained on one series at a time. It says nothing about daily, product-level data with many related series, where models trained across many series later did well (M4, M5).
- Accuracy is the only target. The forecasts are never connected to a decision, so it does not show whether the accuracy differences matter in cost terms.
- No intermittent (mostly zero) series, which are the norm at product-store level. In the M5 data used in my notebook, 68% of product-store-days are zero.

**5. What would I ask the authors?**
If the methods were ranked by the inventory cost their forecasts cause, with stockouts costing more than overstock, rather than by sMAPE, would the statistical methods still win, or could a method that is worse on sMAPE come out cheaper?
