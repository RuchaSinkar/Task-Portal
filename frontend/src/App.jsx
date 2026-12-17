import { useState } from "react";
import Sidebar from "./components/Sidebar";

import Dashboard from "./pages/Dashboard";
import FileSearch from "./pages/FileSearch";
import EmailToExcel from "./pages/EmailToExcel";
import PDFToExcel from "./pages/PDFToExcel";
import SMTPGuide from "./pages/SMTPGuide";
import DatabricksRisk from "./pages/DatabricksRisk";
import PowerAutomateAndBot from "./pages/PowerAutomateAndBot";

import "./App.css";

const pageTitles = {
  dashboard: "Dashboard",
  files: "File Search",
  email: "Email to Excel",
  pdf: "PDF to Excel",
  smtp: "SMTP Guide",
  databricks: "Databricks & Risk",
  powerautomateandbot: "Power Automate & Bot Developmemt",

};

export default function App() {
  const [activePage, setActivePage] = useState("dashboard");

  const pages = {
    dashboard: <Dashboard setActivePage={setActivePage} />,
    files: <FileSearch />,
    email: <EmailToExcel />,
    pdf: <PDFToExcel />,
    smtp: <SMTPGuide />,
    databricks: <DatabricksRisk />,
    powerautomateandbot:<PowerAutomateAndBot/>,
  };

  return (
    <div className="app-layout">
      <Sidebar activePage={activePage} setActivePage={setActivePage} />

      <main className="main-content">
        <header className="topbar">
          <span>Workspace / {pageTitles[activePage]}</span>
          <span className="topbar-status"><i /> System Online</span>
        </header>

        <div className="page-content">
          {pages[activePage]}
        </div>
      </main>
    </div>
  );
}