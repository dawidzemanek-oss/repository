from fastapi import FastAPI, HTTPException
from worker import count_people_task, celery_app
import os

app = FastAPI(title="Licznik Osób - Projekt")


# Endpoint 1: Plik z dysku (wymóg na 3)
@app.get("/count/local")
async def count_local_file(path: str):
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Plik nie istnieje")

    task = count_people_task.delay(source_type="local", source_path=path)
    return {"task_id": task.id, "message": "Zadanie w kolejce"}


# Endpoint 2: URL z neta (wymóg na 4)
@app.get("/count/url")
async def count_url_file(url: str):
    task = count_people_task.delay(source_type="url", source_path=url)
    return {"task_id": task.id, "message": "Zadanie w kolejce"}


# Endpoint 3: Status (wymóg na 4)
@app.get("/status/{task_id}")
async def get_task_status(task_id: str):
    result = celery_app.AsyncResult(task_id)

    if result.state == 'PENDING':
        return {"state": "Przetwarzanie..."}
    elif result.state == 'SUCCESS':
        return {"state": "Gotowe", "wynik": result.result}
    elif result.state == 'FAILURE':
        return {"state": "Błąd", "error": str(result.result)}

    return {"state": result.state}