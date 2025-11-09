# DndAntagonistServiceLLM
A small FastApi service for generating antagonists in dnd parties with LLM

How to launch the application:
1) Download LM Studio. In LM Studio download model "openai/gpt-oss-20b". Then load it and launch local server on port 1234
2) Launch "main.exe" in "output" folder
3) Now you can send POST http requests to "http://localhost:8000/generate". For example, through Postman client

The request has a json object request body, where you can input parameters:
1) age
2) race
3) sex
4) alignment
5) party_story

All the parameters are strings, so the "age" value can be "very old" or "child", for example.
If some or all of the parameters are missing they will have a default value "Any".
If "party_story" is an existing parameter the antagonist's story will be connected to it.
