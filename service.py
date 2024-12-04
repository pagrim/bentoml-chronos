import bentoml
import numpy as np
from transformers import pipeline

@bentoml.service(resources={"cpu": "200m", "memory": "512Mi"})
class ChronosService:

    def __init__(self):
        self.pipeline = pipeline("amazon/chronos-t5-small")

    @bentoml.api
    def predict(self, context: np.array):
        prediction_length = 24
        forecast = pipeline.predict(context, prediction_length)
        return forecast

