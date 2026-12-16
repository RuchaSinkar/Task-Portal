
import { useEffect, useState } from "react";
import API_BASE_URL from "../services/api";

const API = `${API_BASE_URL}/api/code`;

const documentDetails = {
  "Video 1 - learning.txt": {
    title: "PropRisk – Python Automation and Risk Management",
    subtitle:
      "Overview of the PropRisk allocation process, Python automation workflow, database connectivity, report generation, deployment, and process monitoring."
  },

  "Video 2 - learning.txt": {
    title: "Databricks",
    subtitle:
      "Introduction to Databricks and the related concepts covered in the learning material."
  }
};

export default function TextFileViewer({ taskId }) {
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState("");
  const [content, setContent] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    async function loadFiles() {
      try {
        setError("");

        const response = await fetch(`${API}/${taskId}/files`);
        const data = await response.json();

        if (!response.ok) {
          throw new Error(data.detail || "Unable to load files.");
        }

        setFiles(data.files || []);
        setSelectedFile(data.files?.[0]?.path || "");
      } catch (err) {
        setError(err.message);
      }
    }

    loadFiles();
  }, [taskId]);

  useEffect(() => {
    if (!selectedFile) {
      setContent("");
      return;
    }

    async function loadContent() {
      setLoading(true);
      setError("");

      try {
        const response = await fetch(
          `${API}/${taskId}/file?path=${encodeURIComponent(selectedFile)}`
        );

        const data = await response.json();

        if (!response.ok) {
          throw new Error(data.detail || "Unable to read this file.");
        }

        setContent(data.content);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadContent();
  }, [taskId, selectedFile]);

  const selectedName = selectedFile.split(/[\\/]/).pop();
  const details = documentDetails[selectedName] || {
    title: selectedName || "Learning Document",
    subtitle: "Reference notes and learning material."
  };

  return (
    <div className="text-file-viewer">
      {error && <p className="error-message">{error}</p>}

      <div className="text-file-layout">
        <div className="text-file-list">
          <h4>Learning Materials</h4>

          {files.map((file) => (
            <button
              key={file.path}
              className={selectedFile === file.path ? "selected" : ""}
              onClick={() => setSelectedFile(file.path)}
            >
              {file.name}
            </button>
          ))}

          {!files.length && !error && (
            <p className="muted">No text files found.</p>
          )}
        </div>

        <div className="text-file-content">
          {selectedFile && (
            <>
              <div className="document-heading">
                <h2>{details.title}</h2>
                <p>{details.subtitle}</p>
              </div>

              <div className="text-file-heading">
                {selectedName}
              </div>

              <pre>
                {loading ? "Loading file..." : content}
              </pre>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
