# pyright: reportMissingImports=false

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Quest Tracker API")

quests: dict[int, dict[str, str | int]] = {}
current_id = 1


class Quest(BaseModel):
    title: str = Field(..., min_length=1)
    hearts: int = Field(..., ge=1, le=3)


@app.post("/quests", status_code=201)
def create_quest(quest: Quest):
    global current_id

    quest_data: dict[str, str | int] = {
        "id": current_id,
        "title": quest.title,
        "hearts": quest.hearts,
    }
    quests[current_id] = quest_data
    current_id += 1
    return {"message": "Quest created successfully", "quest": quest_data}


@app.get("/quests/{quest_id}")
def get_quest(quest_id: int):
    if quest_id not in quests:
        raise HTTPException(status_code=404, detail="Quest ID not found")
    return {"message": "Success", "quest": quests[quest_id]}


@app.get("/", response_class=HTMLResponse)
def frontend():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Quest Backend Tester</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 450px;
                margin: 40px auto;
            }
            input, button {
                padding: 8px;
                box-sizing: border-box;
            }
            pre {
                background: #eee;
                padding: 10px;
                min-height: 40px;
                white-space: pre-wrap;
            }
        </style>
    </head>
    <body>
        <h2>Quest Backend Tester</h2>

        <h3>1. Create Quest (POST)</h3>
        <input id="title" placeholder="Quest Title" value="Defeat Boss"><br><br>
        <input id="hearts" type="number" min="1" max="3" placeholder="Hearts (1-3)" value="2"><br><br>
        <button onclick="addQuest()">Create Quest</button>

        <h3>2. Get Quest (GET)</h3>
        <input id="qid" type="number" placeholder="Enter Quest ID" value="1"><br><br>
        <button onclick="fetchQuest()">Get Quest</button>

        <h3>Output:</h3>
        <pre id="res"></pre>

        <script>
            async function addQuest() {
                const response = await fetch('/quests', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        title: document.getElementById('title').value,
                        hearts: Number(document.getElementById('hearts').value)
                    })
                });
                const body = await response.json();
                document.getElementById('res').innerText =
                    'Status: ' + response.status + '\\n' + JSON.stringify(body, null, 2);
            }

            async function fetchQuest() {
                const id = document.getElementById('qid').value;
                const response = await fetch('/quests/' + id);
                const body = await response.json();
                document.getElementById('res').innerText =
                    'Status: ' + response.status + '\\n' + JSON.stringify(body, null, 2);
            }
        </script>
    </body>
    </html>
    """

