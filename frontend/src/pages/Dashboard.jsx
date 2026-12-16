const tasks = [
  { title: "File Search", description: "Search files across selected folders", icon: "▤", id: "files" },
  { title: "Email to Excel", description: "Extract email information into Excel", icon: "✉", id: "email" },
  { title: "PDF to Excel", description: "Extract and organize PDF content", icon: "▧", id: "pdf" },
  { title: "SMTP Configuration", description: "View SMTP setup documentation", icon: "⚙", id: "smtp" },
  { title: "Databricks & Risk", description: "Explore technical learning notes", icon: "▥", id: "databricks" },
];

export default function Dashboard({ setActivePage }) {
  return (
    <>
      <div className="welcome">
        <div>
          <p className="eyebrow">WORKSPACE OVERVIEW</p>
          <h1>Python Task Portal</h1>
          <p>Access and manage your assigned automation tasks from one place.</p>
        </div>
        <div className="welcome-icon">⌘</div>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <span>Total Tasks</span>
          <h2>5</h2>
          <small>Assigned tasks</small>
        </div>
        <div className="stat-card">
          <span>Automation Tools</span>
          <h2>3</h2>
          <small>Python-based tools</small>
        </div>
        <div className="stat-card">
          <span>Documentation</span>
          <h2>2</h2>
          <small>Reference guides</small>
        </div>
      </div>

      <div className="section-heading">
        <div>
          <h2>Available Tasks</h2>
          <p>Select a task to get started.</p>
        </div>
      </div>

      <div className="task-grid">
        {tasks.map((task) => (
          <button className="task-card" key={task.id} onClick={() => setActivePage(task.id)}>
            <div className="task-icon">{task.icon}</div>
            <h3>{task.title}</h3>
            <p>{task.description}</p>
            <span className="task-link">Open task →</span>
          </button>
        ))}
      </div>
    </>
  );
}