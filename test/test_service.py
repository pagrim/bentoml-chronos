from unittest.mock import patch, MagicMock
import torch
from service import ChronosService
import pytest

@pytest.mark.asyncio
@patch('service.ChronosPipeline.from_pretrained')
async def test_predict(mock_pipeline):

    num_timeseries = 5
    num_samples = 1
    prediction_length = 24
    context_length = 168
    context = torch.rand(num_timeseries, context_length)

    expected_shape = (num_timeseries, num_samples, prediction_length)
    mock_predict = MagicMock()
    mock_predict.predict.return_value = torch.randn(*expected_shape)
    mock_pipeline.return_value = mock_predict

    service = ChronosService()
    forecast = await service.predict(predict_context=context, prediction_length=prediction_length, num_samples=num_samples)

    mock_pipeline.assert_called_once()
    assert isinstance(forecast, torch.Tensor), "The output should be a pytorch tensor"
    assert forecast.shape == expected_shape, "Forecast is of expected shape"