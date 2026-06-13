from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


@app.route("/")
def index():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]

    tasks = load_tasks()

    tasks.append({
        "id": len(tasks) + 1,
        "title": title
    })

    save_tasks(tasks)

    return redirect(url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    tasks = load_tasks()

    task = next((t for t in tasks if t["id"] == task_id), None)

    if not task:
        return "Task not found"

    if request.method == "POST":
        task["title"] = request.form["title"]
        save_tasks(tasks)

        return redirect(url_for("index"))

    return render_template("edit.html", task=task)


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    tasks = load_tasks()

    tasks = [t for t in tasks if t["id"] != task_id]

    save_tasks(tasks)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)