# Weibull methodology

For a two-parameter Weibull distribution with shape \(\beta>0\) and scale \(\eta>0\):

- Reliability: \(R(t)=\exp[-(t/\eta)^\beta]\)
- Cumulative probability of failure: \(F(t)=1-R(t)\)
- Hazard rate: \(h(t)=(\beta/\eta)(t/\eta)^{\beta-1}\)
- Mean time to failure: \(\eta\,\Gamma(1+1/\beta)\)

The current fit uses maximum-likelihood fitting on observed synthetic event times only. It does not correctly incorporate right-censored observations even though the sample schema contains an event indicator. Do not use it for censored life data without implementing a validated likelihood and suitable confidence intervals.

Interpret beta cautiously: beta below one is associated with decreasing hazard in the idealized model, beta near one with constant hazard, and beta above one with increasing hazard. Model suitability, population homogeneity, censoring, competing risks and confidence bounds must be assessed for real datasets.
