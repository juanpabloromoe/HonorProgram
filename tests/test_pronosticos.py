import numpy as np
import pytest
from statsmodels.tsa.holtwinters import Holt, SimpleExpSmoothing

from src.metricas import costo_asimetrico, mae, mape, rmse
from src.pronosticos import (
    ingenuo, ingenuo_estacional, mejor_alpha, suavizamiento_exponencial, suavizamiento_holt,
)

Y = np.array([120.0, 135, 128, 140, 152, 149, 160])


def test_ses_a_mano():
    # F1 = 120; F2 = .3*120 + .7*120 = 120; F3 = .3*135 + .7*120 = 124.5
    ajuste, pron = suavizamiento_exponencial(Y[:3], 2, alpha=0.3)
    assert ajuste.tolist() == pytest.approx([120, 120, 124.5])
    # F4 = .3*128 + .7*124.5 = 125.55
    assert pron.tolist() == pytest.approx([125.55, 125.55])


@pytest.mark.parametrize("alpha", [0.1, 0.3, 0.8])
def test_ses_igual_a_statsmodels(alpha):
    ajuste, pron = suavizamiento_exponencial(Y, 3, alpha, nivel_inicial=Y[0])
    sm = SimpleExpSmoothing(Y, initialization_method="known", initial_level=Y[0]).fit(
        smoothing_level=alpha, optimized=False)
    np.testing.assert_allclose(ajuste, sm.fittedvalues)
    np.testing.assert_allclose(pron, sm.forecast(3))


def test_holt_igual_a_statsmodels():
    ajuste, pron = suavizamiento_holt(Y, 3, 0.4, 0.2, nivel_inicial=118, tendencia_inicial=5)
    sm = Holt(Y, initialization_method="known", initial_level=118, initial_trend=5).fit(
        smoothing_level=0.4, smoothing_trend=0.2, optimized=False)
    np.testing.assert_allclose(ajuste, sm.fittedvalues)
    np.testing.assert_allclose(pron, sm.forecast(3))


def test_ingenuos():
    assert ingenuo(Y, 2)[1].tolist() == [160, 160]
    assert ingenuo_estacional(Y, 3, m=2)[1].tolist() == [149, 160, 149]


def test_mejor_alpha_en_rejilla():
    assert 0.05 <= mejor_alpha(Y) <= 1


def test_metricas():
    real, pron = [10, 0, 20], [12, 1, 15]
    assert mae(real, pron) == pytest.approx(8 / 3)
    assert rmse(real, pron) == pytest.approx(np.sqrt(30 / 3))
    valor, excluidos = mape(real, pron)
    assert excluidos == 1 and valor == pytest.approx(100 * (0.2 + 0.25) / 2)
    # 5 unidades faltantes a 3 c/u + 3 unidades sobrantes a 1 c/u
    assert costo_asimetrico(real, pron, c_faltante=3, c_exceso=1) == 5 * 3 + 3 * 1
