import bentoml
import torch
from chronos import ChronosPipeline
from typing import Annotated
from bentoml.validators import Shape, DType
from pydantic import Field


@bentoml.service(resources={"cpu": "200m", "memory": "512Mi"})
class ChronosService:

    def __init__(self):
        self.pipeline = ChronosPipeline.from_pretrained(
            "amazon/chronos-t5-small",
            torch_dtype=torch.bfloat16,
        )

    @bentoml.api
    async def predict(self, predict_context: Annotated[torch.Tensor, Shape((5, 168)), DType("float32")] = Field(
        description="Tensor of 5 time series of length 24*7=168"),
                prediction_length: int = Field(description="Length of prediction"),
                num_samples: int = Field(description="Number of samples to predict for")) -> torch.Tensor:
        forecast = self.pipeline.predict(list(predict_context), prediction_length, num_samples)
        return forecast
