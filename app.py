print("Hello I'm 2555051 - Budaev Georgii")
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Docker Practice</title>
        <style>
            body {
                background-color: #183f32;
                color: #78c5a3;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            h1 {
                font-size: 36px;
                text-align: center;
            }
        </style>
    </head>
    <body>
        <h1>Hello I'm 2555051 - Budaev Georgii</h1>
    </body>
    </html>
    """

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)