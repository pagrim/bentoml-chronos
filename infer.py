import bentoml
import torch

if __name__ == '__main__':

    context = torch.load('data/sample-context.pt')
    with bentoml.SyncHTTPClient("http://localhost:3000") as client:
        result = client.predict(
            predict_context=context, prediction_length=24, num_samples=1
        )

    print(result)
