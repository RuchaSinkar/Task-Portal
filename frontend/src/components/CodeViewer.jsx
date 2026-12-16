
import { useEffect, useState } from "react";
import "../components/EmailCodeViewer.css";
import API_BASE_URL from "../services/api";

const API = `${API_BASE_URL}/api/code`;

export default function CodeViewer({ taskId, onClose }) {
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState("");
  const [code, setCode] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    async function loadFiles() {
      try {
        setError("");

        const response = await fetch(`${API}/${taskId}/files`);
        const data = await response.json();

        if (!response.ok) throw new Error(data.detail);

        setFiles(data.files || []);

        if (data.files?.length) {
          setSelectedFile(data.files[0].path);
        } else {
          setSelectedFile("");
          setCode("");
        }
      } catch (err) {
        setError(err.message || "Unable to load files");
      }
    }

    setFiles([]);
    setSelectedFile("");
    setCode("");
    loadFiles();
  }, [taskId]);

  useEffect(() => {
    if (!selectedFile) return;

    async function loadCode() {
      setLoading(true);
      setError("");
      setCode("");
      setCopied(false);

      try {
        const response = await fetch(
          `${API}/${taskId}/file?path=${encodeURIComponent(selectedFile)}`
        );

        const data = await response.json();

        if (!response.ok) throw new Error(data.detail);

        setCode(data.content);
      } catch (err) {
        setError(err.message || "Unable to load code");
      } finally {
        setLoading(false);
      }
    }

    loadCode();
  }, [taskId, selectedFile]);

  async function copyCode() {
    try {
      await navigator.clipboard.writeText(code);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      setError("Unable to copy code. Check browser clipboard permissions.");
    }
  }

  return (
    <div className="code-viewer">
      <div className="code-viewer-header">
        <div>
          <h2>Source Code</h2>
          <p>View the actual implementation of this task.</p>
        </div>

        <button
          onClick={onClose}
          className="code-close-button"
          type="button"
        >
          Close
        </button>
      </div>

      {error && <div className="code-error">{error}</div>}

      <div className="code-files-section">
        <h4>Project Files</h4>

        <div className="code-file-tabs">
          {files.map((file) => (
            <button
              key={file.path}
              type="button"
              className={`code-file-tab ${
                selectedFile === file.path ? "active" : ""
              }`}
              onClick={() => setSelectedFile(file.path)}
              title={file.name}
            >
              <span className="code-file-icon">▤</span>
              {file.name}
            </button>
          ))}

          {!files.length && !error && (
            <p className="muted">No source files found.</p>
          )}
        </div>
      </div>

      <div className="code-content">
        <div className="code-toolbar">
          <span className="code-filename">
            <span>▤</span>
            {selectedFile || "Select a file"}
          </span>

          <button
            type="button"
            className="code-copy-button"
            disabled={!code || loading}
            onClick={copyCode}
          >
            {copied ? "Copied!" : "Copy Code"}
          </button>
        </div>

        <pre className="code-pre">
          <code>
            {loading
              ? "Loading source code..."
              : code || "Select a project file to view its contents."}
          </code>
        </pre>
      </div>
    </div>
  );
}
