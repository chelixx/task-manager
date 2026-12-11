const form = document.querySelector("#task-form");
const titleInput = document.querySelector("#task-title");
const taskList = document.querySelector("#task-list");
const taskCount = document.querySelector("#task-count");
const emptyState = document.querySelector("#empty-state");
const message = document.querySelector("#message");

async function loadTasks() {
  const response = await fetch("/api/tasks");
  const tasks = await response.json();
  taskList.replaceChildren();

  tasks.forEach((task) => {
    const item = document.createElement("li");
    item.className = "task-item";
    const title = document.createElement("span");
    title.className = "task-title";
    title.textContent = task.title;
    item.append(title);
    taskList.append(item);
  });

  taskCount.textContent = `${tasks.length} задач`;
  emptyState.hidden = tasks.length > 0;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  message.textContent = "";
  const response = await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: titleInput.value }),
  });

  if (!response.ok) {
    message.textContent = "Не удалось добавить задачу. Проверь название.";
    return;
  }

  titleInput.value = "";
  await loadTasks();
  titleInput.focus();
});

loadTasks();
