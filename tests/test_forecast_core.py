from forecast_core import ForecastCore, ForecastModel

def test_get_model_info():
    core = ForecastCore()
    model_info = core.get_model_info(ForecastModel.ARIMA)
    assert model_info.name == "ARIMA"
    assert model_info.assumptions == "Stationary time series"
    assert model_info.limitations == "Assumes linear relationships"
    assert model_info.recommended_use_cases == "Financial forecasting, traffic forecasting"

def test_list_models():
    core = ForecastCore()
    models = core.list_models()
    assert len(models) == 5
    assert ForecastModel.ARIMA in models
    assert ForecastModel.PROPHET in models
    assert ForecastModel.LSTM in models
    assert ForecastModel.EXPO_SMOOTH in models
    assert ForecastModel.SEASONAL_DECOMPOSITION in models

def test_get_model_info_invalid_model():
    core = ForecastCore()
    try:
        core.get_model_info("invalid_model")
        assert False, "Expected KeyError"
    except KeyError:
        assert True

def test_list_models_empty():
    core = ForecastCore()
    core.models = {}
    models = core.list_models()
    assert len(models) == 0
