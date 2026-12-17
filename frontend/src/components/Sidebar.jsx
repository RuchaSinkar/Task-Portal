import { Workflow } from "lucide-react";

const menuItems = [
  { id: "dashboard", icon: "⌂", label: "Dashboard" },
  { id: "files", icon: "▤", label: "File Search" },
  { id: "email", icon: "✉", label: "Email to Excel" },
  { id: "pdf", icon: "▧", label: "PDF to Excel" },
  { id: "smtp", icon: "⚙", label: "SMTP Guide" },
  { id: "databricks", icon: "▥", label: "Databricks & Risk" },
  { id: "powerautomateandbot", icon: <Workflow size={20} />, label: "Power Automate & Bots" },
];

export default function Sidebar({ activePage, setActivePage }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">T</div>
        <div>
          <h2>TaskPortal</h2>
          <span>Python Automation Hub</span>
        </div>
      </div>

      <p className="menu-heading">WORKSPACE</p>

      <nav>
        {menuItems.map((item) => (
          <button
            key={item.id}
            className={`nav-item ${activePage === item.id ? "active" : ""}`}
            onClick={() => setActivePage(item.id)}
          >
            <span className="nav-icon">{item.icon}</span>
            {item.label}
          </button>
        ))}
      </nav>

      <div className="sidebar-footer">
        <span className="status-dot"></span>
        Local environment
      </div>
    </aside>
  );
}