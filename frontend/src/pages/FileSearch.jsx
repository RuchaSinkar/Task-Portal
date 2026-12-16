import { useState } from "react";
import PageHeader from "../components/PageHeader";
import CodeViewer from "../components/CodeViewer";
import API_BASE_URL from "../services/api";

const API = `${API_BASE_URL}/api/files/search`;

export default function FileSearch() {
  const [names, setNames] = useState("");
  const [location, setLocation] = useState("");
  const [extension, setExtension] = useState("");

  const [results, setResults] = useState([]);
  const [notFound, setNotFound] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);

  const [showCode, setShowCode] = useState(false);

  async function searchFiles(e) {
    e.preventDefault();

    if (!names.trim()) {
      setError("Please enter a file name.");
      return;
    }

    setLoading(true);
    setError("");
    setSearched(false);
    setResults([]);
    setNotFound([]);

    try {
      const response = await fetch(API, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          file_names: names.split(",").map(n => n.trim()).filter(Boolean),
          search_location: location.trim() || null,
          extension: extension.trim() || null
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Search failed.");
      }

      setResults(data.results || []);
      setNotFound(data.not_found || []);
      setSearched(true);

    } catch (err) {
      setError(err.message || "Could not connect to the backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <PageHeader
        title="File Search"
        subtitle="Find files and view their information across your computer."
      />

      <div className="panel">
        <h3>Search Configuration</h3>

        <form onSubmit={searchFiles}>
          <label>File Name *</label>
          <input
            value={names}
            onChange={(e) => setNames(e.target.value)}
            placeholder="Enter file name(s), e.g. main, report"
            required
          />

          <label>Search Folder (Optional)</label>
          <input
            value={location}
            onChange={(e) => setLocation(e.target.value)}
            placeholder="Leave blank to search your user folder"
          />

          <label>File Extension (Optional)</label>
          <input
            value={extension}
            onChange={(e) => setExtension(e.target.value)}
            placeholder="Example: .pdf, .py, .xlsx"
          />

          <button className="primary-button" disabled={loading}>
            {loading ? "Searching..." : "Search Files"}
          </button>
        </form>
      </div>

      {error && (
        <div className="error-message">{error}</div>
      )}

      {searched && (
        <div className="panel results-panel">
          <div className="section-heading">
            <h3>Search Results</h3>
            <span className="result-count">
              {results.length} files found
            </span>
          </div>

          {results.length === 0 ? (
            <p>No matching files found. Check the file name or search folder.</p>
          ) : (
            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>File Name</th>
                    <th>Path</th>
                    <th>Size</th>
                    <th>Extension</th>
                    <th>Modified</th>
                  </tr>
                </thead>

                <tbody>
                  {results.map((file, index) => (
                    <tr key={index}>
                      <td>{file.file_name}</td>
                      <td className="path-cell">{file.file_path}</td>
                      <td>{file.file_size_kb} KB</td>
                      <td>{file.extension || "—"}</td>
                      <td>{file.modified_date}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {notFound.length > 0 && (
            <div className="info-box">
              <strong>Names without matches:</strong>
              <p>{notFound.join(", ")}</p>
            </div>
          )}
        </div>
      )}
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
            taskId="files"
            onClose={() => setShowCode(false)}
            />
        )}
        </div>

    </>
  );
}