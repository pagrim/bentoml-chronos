# BentoML Chronos
The code in this repository was used to investigate the Bento ML inference service using a simple example with the Chronos timeseries forecasting LLM. There's an [article in my blog about it](https://pagrim.github.io/post/bentoml-chronos/).

## Usage
Run `poetry install` in the project directory to install bentoml related dependencies required to build the project. It's recommended to use a base python environment of 3.10 for this, for example by using a pyenv virtual environment.

BentoML uses the concept of a `bento` to represent the concept of a service which can be deployed:
* Run `docker build -t py310-slim-bookworm-base -f base.Dockerfile .` see the Docker Desktop & Debian APT section below.
* Run `poetry run bentoml build` to create a bento, noting the name of the bento.
* Run `poetry run bentoml containerize <bento name>` to create a Docker image from the bento
* Lastly, start the docker image with `docker run --rm -p 3000:3000 -t <bento name>`. The name of the docker image created should be the same as the name of the bento.

You can use the `infer.py` python script to make an example request from the service.

## Development
To run the tests or the `notebooks/chronos_example.ipynb` notebook to evaluate the timeseries forecast from the service. You will need to run `poetry install --dev` to add the development dependencies into the environment.

## Docker Desktop & Debian APT Issue
Whilst developing this I found that I was getting hash sum mismatches for debian dependencies when trying to containerize the Bento, i.e. build the docker image. To get around this I created a base image Dockerfile with some additional apt config settings and then used this image as the base for my docker build. This may not be necessary for your container software, the issue was related to my version of Docker Desktop and my OS. If this is not necessary you can skip this step by replacing the `base_image` setting in the `pyproject.toml` file with `python:3.10-slim-bookworm` directly. 

Enjoy your bento!
