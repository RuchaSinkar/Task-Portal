
import { useEffect, useState } from "react";
import PageHeader from "../components/PageHeader";
import "../components/EmailCodeViewer.css";
import API_BASE_URL from "../services/api";
import CodeViewer from "../components/CodeViewer";
const API = `${API_BASE_URL}/api`;

export default function EmailToExcel() {
  const [status, setStatus] = useState("Loading...");
  const [lastChecked, setLastChecked] = useState("Not checked yet");
  const [totalEmails, setTotalEmails] = useState(0);
  const [newEmails, setNewEmails] = useState(0);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [showCode, setShowCode] = useState(false);

  async function loadStatus() {
    try {
      const response = await fetch(`${API}/email/status`);
      if (!response.ok) throw new Error("Unable to fetch status");

      const data = await response.json();

      setStatus(data.running ? "Running" : "Stopped");
      setLastChecked(data.last_checked || "Not checked yet");
      setTotalEmails(data.total_emails ?? 0);
      setNewEmails(data.new_emails ?? 0);
    } catch {
      setStatus("Backend unavailable");
    }
  }

  useEffect(() => {
    loadStatus();
    const interval = setInterval(loadStatus, 5000);
    return () => clearInterval(interval);
  }, []);

  async function schedulerAction(action) {
    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(`${API}/email/${action}`, {
        method: "POST",
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Operation failed");
      }

      setMessage(data.message || "Operation completed.");
      await loadStatus();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  async function downloadExcel() {
    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(`${API}/email/download`);

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail || "Excel download failed");
      }

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement("a");

      link.href = url;
      link.download = "gmail_emails.xlsx";
      document.body.appendChild(link);
      link.click();
      link.remove();

      window.URL.revokeObjectURL(url);
      setMessage("Excel file downloaded successfully.");
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  const statusClass =
    status === "Running"
      ? "email-status-running"
      : status === "Stopped"
      ? "email-status-stopped"
      : "email-status-warning";

  return (
    <>
      <PageHeader
        title="Email to Excel"
        subtitle="Automatically extract Gmail information and organize it into an Excel spreadsheet."
      />

      <div className="panel email-tool">
        <div className="email-tool-heading">
          <div className="large-icon">✉</div>
          <div>
            <h2>Gmail Email Extraction</h2>
            <p className="muted">
              Extract sender, subject, received date, day and time from Gmail
              and export the information into Excel.
            </p>
          </div>
        </div>

        <div className="email-status-panel">
          <div>
            <span className="email-section-label">Scheduler Status</span>
            <p className={`email-status ${statusClass}`}>
              <span className="email-status-dot" />
              {status}
            </p>
            <p className="muted email-helper">
              Automatic Gmail checks run every 10 minutes.
            </p>
          </div>
        </div>

        <div className="email-stats">
          <div className="email-stat-card">
            <span className="email-section-label">Total Emails Exported</span>
            <h2>{totalEmails}</h2>
            <p className="muted">Emails saved in Excel</p>
          </div>

          <div className="email-stat-card">
            <span className="email-section-label">New Emails Found</span>
            <h2>{newEmails}</h2>
            <p className="muted">Added during the last check</p>
          </div>
        </div>

        <div className="email-last-checked">
          <span className="email-section-label">Last Checked</span>
          <p>{lastChecked}</p>
        </div>

        <div className="email-actions">
          <button
            className="email-action-button email-primary"
            onClick={() => schedulerAction("start")}
            disabled={loading || status === "Running"}
          >
            Start Scheduler
          </button>

          <button
            className="email-action-button email-secondary"
            onClick={() => schedulerAction("stop")}
            disabled={loading || status !== "Running"}
          >
            Stop Scheduler
          </button>

          <button
            className="email-action-button email-secondary"
            onClick={() => schedulerAction("check")}
            disabled={loading}
          >
            Check Now
          </button>

          <button
            className="email-action-button email-primary"
            onClick={downloadExcel}
            disabled={loading}
          >
            Download Excel
          </button>
        </div>

        {loading && (
          <p className="email-loading">Please wait, processing request...</p>
        )}

        {message && (
          <div className="email-message">
            {message}
          </div>
        )}
      </div>
      <div className="panel">
              <h3>Implementation</h3>
              <p className="muted">
                  Want to understand how File Search works internally?
              </p>
      
              <button
                  className="primary-button"
                  onClick={() => setShowCode(!showCode)}
              >
                  {showCode ? "Hide Code" : "View Code"}
              </button>
      
              {showCode && (
                  <CodeViewer
                  taskId="email"
                  onClose={() => setShowCode(false)}
                  />
              )}
              </div>
      
    </>
  );
}
