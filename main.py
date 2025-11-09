from http import HTTPStatus

import uvicorn
import json
import requests
import yaml
from fastapi import FastAPI, Response, status
from pydantic.v1 import BaseModel


class AntagonistTemplate(BaseModel):
    age: str | None = None
    race: str | None = None
    sex: str | None = None
    alignment: str | None = None
    party_story: str | None = None

app = FastAPI()
config = yaml.safe_load(open("config.yml"))
root = config["llm_root"]
generate_endpoint = root + config["generate_endpoint"]

@app.post("/generate")
async def read_root(antagonist_template: AntagonistTemplate, response: Response):
    with open ("request_template.json") as request_file:
        request_template = json.load(request_file)

    message_str = request_template["messages"][1]["content"]
    for field, value in antagonist_template.__dict__.items():
        value = "Any" if value is None else value
        message_str = message_str.replace(f"[{field}]", value)

    request_template["messages"][1]["content"] = message_str
    try:
        llm_response = requests.post(generate_endpoint, json=request_template)
    except requests.exceptions.ConnectionError:
        response.status_code=HTTPStatus.INTERNAL_SERVER_ERROR
        return {"error": "The service is unavailable"}

    return llm_response.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
