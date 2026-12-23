
from flask import Flask, request, redirect

app = Flask(__name__)
tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()
        if task:
            tasks.append({"name": task, "completed": False})
        return redirect("/")

    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed

    items = ""

    for i, task in enumerate(tasks):
        status = "Completed" if task["completed"] else "Pending"

        items += f"""
        <li>
            <b>{task['name']}</b> - {status}
            <a href="/complete/{i}">Complete</a>
            <a href="/delete/{i}">Delete</a>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>

        <style>
            body {{
                font-family: Arial;
                background: #f4f6f9;
                margin: 0;
                padding: 30px;
            }}

            .container {{
                max-width: 850px;
                margin: auto;
            }}

            h1 {{
                color: #2563eb;
            }}

            .cards {{
                display: flex;
                gap: 15px;
                margin: 25px 0;
            }}

            .card {{
                background: white;
                padding: 20px;
                flex: 1;
                border-radius: 8px;
                text-align: center;
                box-shadow: 0 2px 5px #ddd;
            }}

            .card h2 {{
                color: #2563eb;
            }}

            .box {{
                background: white;
                padding: 20px;
                border-radius: 8px;
                margin-top: 20px;
            }}

            input {{
                padding: 12px;
                width: 65%;
                border: 1px solid #ccc;
                border-radius: 5px;
            }}

            button {{
                padding: 12px 18px;
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }}

            li {{
                padding: 15px;
                border-bottom: 1px solid #ddd;
            }}

            a {{
                margin-left: 10px;
                color: #2563eb;
                text-decoration: none;
            }}

            @media(max-width: 600px) {{
                .cards {{
                    flex-direction: column;
                }}

                input {{
                    width: 90%;
                    margin-bottom: 10px;
                }}
            }}
        </style>
    </head>

    <body>
    <div class="container">

        <h1>Student Task Tracker</h1>
        <p>Welcome! Manage your daily tasks easily.</p>

        <div class="cards">
            <div class="card">
                <h3>Total Tasks</h3>
                <h2>{total}</h2>
            </div>

            <div class="card">
                <h3>Completed</h3>
                <h2>{completed}</h2>
            </div>

            <div class="card">
                <h3>Pending</h3>
                <h2>{pending}</h2>
            </div>
        </div>

        <div class="box">
            <h2>Add New Task</h2>

            <form method="POST">
                <input name="task"
                placeholder="Enter your task..." required>
                <button type="submit">Add Task</button>
            </form>
        </div>

        <div class="box">
            <h2>My Tasks</h2>
            <ul>{items}</ul>
        </div>

    </div>
    </body>
    </html>
    """


@app.route("/complete/<int:index>")
def complete(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
    return redirect("/")


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
