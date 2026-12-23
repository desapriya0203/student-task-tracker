
from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()

        if task:
            tasks.append({
                "name": task,
                "completed": False
            })

        return redirect("/")
    total_tasks = len(tasks)

    completed_tasks = sum(
    1 for task in tasks if task["completed"]
)

    pending_tasks = total_tasks - completed_tasks
    
    items = ""

    for i, task in enumerate(tasks):
        status = "Completed" if task["completed"] else "Pending"

        items += f"""
        <li>
            {task['name']} - {status}
            <a href="/complete/{i}">Complete</a>
            <a href="/delete/{i}">Delete</a>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker - Version 2</h1>
        <h2>Task Summary</h2>

<p>Total Tasks: {total_tasks}</p>
<p>Completed Tasks: {completed_tasks}</p>
<p>Pending Tasks: {pending_tasks}</p>

        <h3>Welcome! Manage your daily tasks easily.</h3>

        <form method="post">
            <input name="task" placeholder="Enter a task" required>
            <button type="submit">Add Task</button>
        </form>

        <h2>My Tasks</h2>
        <ul>{items}</ul>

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
