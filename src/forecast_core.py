from dataclasses import dataclass
from enum import Enum
from typing import List

class ForecastModel(str, Enum):
    ARIMA = "arima"
    PROPHET = "prophet"
    LSTM = "lstm"
    EXPO_SMOOTH = "exponential_smoothing"
    SEASONAL_DECOMPOSITION = "seasonal_decomposition"

@dataclass
class ForecastModelInfo:
    name: str
    assumptions: str
    limitations: str
    recommended_use_cases: str

class ForecastCore:
    def __init__(self):
        self.models = {
            ForecastModel.ARIMA: ForecastModelInfo(
                name="ARIMA",
                assumptions="Stationary time series",
                limitations="Assumes linear relationships",
                recommended_use_cases="Financial forecasting, traffic forecasting"
            ),
            ForecastModel.PROPHET: ForecastModelInfo(
                name="Prophet",
                assumptions="Non-stationary time series",
                limitations="Can be computationally expensive",
                recommended_use_cases="Long-term forecasting, seasonal forecasting"
            ),
            ForecastModel.LSTM: ForecastModelInfo(
                name="LSTM",
                assumptions="Non-stationary time series",
                limitations="Can be difficult to tune",
                recommended_use_cases="Short-term forecasting, real-time forecasting"
            ),
            ForecastModel.EXPO_SMOOTH: ForecastModelInfo(
                name="Exponential Smoothing",
                assumptions="Stationary time series",
                limitations="Assumes constant trend",
                recommended_use_cases="Short-term forecasting, inventory management"
            ),
            ForecastModel.SEASONAL_DECOMPOSITION: ForecastModelInfo(
                name="Seasonal Decomposition",
                assumptions="Seasonal time series",
                limitations="Can be sensitive to parameter choice",
                recommended_use_cases="Long-term forecasting, seasonal forecasting"
            )
        }

    def get_model_info(self, model: ForecastModel) -> ForecastModelInfo:
        if not isinstance(model, ForecastModel):
            raise KeyError("Invalid model")
        return self.models.get(model)

    def list_models(self) -> List[ForecastModel]:
        return list(self.models.keys())
