# BentoML Chronos
The code in this repository was used to investigate the Bento ML inference service using a simple example with the Chronos timeseries forecasting LLM. There's an [article in my blog about it](https://pagrim.github.io/post/bentoml-chronos/).

## Usage
In a virtual environment install the python requirements. This will install packages to run local inference as well as run the BentoML service as a local Docker container:
```
python -m venv .venv
.venv/bin/activate
pip install -r requirements.txt
```

BentoML uses the concept of a `bento` to represent the concept of a service which can be deployed:
* Run `bentoml build` in this directory to create a bento, noting the name of the bento.
* Run `bentoml containerize <bento name>` to create a Docker image from the bento
* Lastly, start the docker image with `docker run --rm -p 3000:3000 -t <bento name>`. The name of the docker image created should be the same as the name of the bento.

You can use the `infer.py` python script to make an example request from the service, or you can use the `notebooks/chronos_example.ipynb` notebook to evaluate the timeseries forecast from the service.

Enjoy your bento!
