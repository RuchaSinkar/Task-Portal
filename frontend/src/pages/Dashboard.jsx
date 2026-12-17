
import { useEffect, useState } from "react";
import API_BASE_URL from "../services/api";

const tasks = [
  {
    title: "File Search",
    description: "Search files across selected folders",
    icon: "▤",
    id: "files",
    type: "tool",
  },
  {
    title: "Email to Excel",
    description: "Extract email information into Excel",
    icon: "✉",
    id: "email",
    type: "tool",
  },
  {
    title: "PDF to Excel",
    description: "Extract and organize PDF content",
    icon: "▧",
    id: "pdf",
    type: "tool",
  },
  {
    title: "SMTP Configuration",
    description: "View SMTP setup documentation",
    icon: "⚙",
    id: "smtp",
    type: "documentation",
  },
  {
    title: "Databricks & Risk",
    description: "Explore technical learning notes",
    icon: "▥",
    id: "databricks",
    type: "documentation",
  },
  {
    title: "Power Automate & Bots",
    description: "Learn desktop, cloud automation and bot development",
    icon: "⌘",
    id: "powerautomateandbot",
    type: "documentation",
  },
];

export default function Dashboard({ setActivePage }) {
  const [fileCounts, setFileCounts] = useState({});
  const [connected, setConnected] = useState(false);
  const [loading, setLoading] = useState(true);

  async function loadDashboard() {
    setLoading(true);

    try {
      const results = await Promise.allSettled(
        tasks.map(async (task) => {
          const response = await fetch(
            `${API_BASE_URL}/api/code/${task.id}/files`
          );

          if (!response.ok) {
            throw new Error("Unable to load task files");
          }

          const data = await response.json();

          return {
            id: task.id,
            count: data.files?.length || 0,
          };
        })
      );

      const counts = {};

      results.forEach((result, index) => {
        if (result.status === "fulfilled") {
          counts[result.value.id] = result.value.count;
        } else {
          counts[tasks[index].id] = 0;
        }
      });

      setFileCounts(counts);
      setConnected(results.some((result) => result.status === "fulfilled"));
    } catch {
      setConnected(false);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadDashboard();

    const interval = setInterval(loadDashboard, 30000);

    return () => clearInterval(interval);
  }, []);

  const automationTools = tasks.filter(
    (task) => task.type === "tool"
  ).length;

  const documentationFiles = tasks
    .filter((task) => task.type === "documentation")
    .reduce((total, task) => total + (fileCounts[task.id] || 0), 0);

  return (
    <>
      <div className="welcome">
        <div>
          <p className="eyebrow">WORKSPACE OVERVIEW</p>
          <h1>Python Task Portal</h1>
          <p>
            Access and manage your assigned automation tasks from one place.
          </p>
        </div>
        <div className="welcome-icon">⌘</div>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <span>Total Tasks</span>
          <h2>{tasks.length}</h2>
          <small>Available modules</small>
        </div>

        <div className="stat-card">
          <span>Automation Tools</span>
          <h2>{automationTools}</h2>
          <small>Python-based tools</small>
        </div>

        <div className="stat-card">
          <span>Documentation</span>
          <h2>{loading ? "..." : documentationFiles}</h2>
          <small>Available reference files</small>
        </div>
      </div>

      <div className="section-heading">
        <div>
          <h2>Available Tasks</h2>
          <p>Select a task to get started.</p>
        </div>

        <button type="button" className="dashboard-refresh" onClick={loadDashboard}>
          ↻ Refresh
        </button>
      </div>

      <div className="task-grid">
        {tasks.map((task) => (
          <button
            className="task-card"
            key={task.id}
            onClick={() => setActivePage(task.id)}
          >
            <div className="task-icon">{task.icon}</div>

            <h3>{task.title}</h3>

            <p>{task.description}</p>

            <div className="task-card-footer">
              <small className="task-file-count">
                {loading
                  ? "Loading files..."
                  : `${fileCounts[task.id] || 0} available file(s)`}
              </small>

              <span className="task-link">Open task →</span>
            </div>
          </button>
        ))}
      </div>

      <div className="dashboard-status">
        <span className={connected ? "status-dot" : "status-dot offline"} />
        {loading
          ? "Checking backend connection..."
          : connected
          ? "Backend connected · Updates every 30 seconds"
          : "Backend unavailable · Check your API server"}
      </div>
    </>
  );
}
