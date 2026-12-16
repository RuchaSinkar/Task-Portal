import PageHeader from "../components/PageHeader";
import TextFileViewer from "../components/TextFileViewer";
export default function SMTPGuide() {
  return (
    <>
      <PageHeader title="SMTP Configuration" subtitle="Reference guide for configuring email communication using SMTP." />
      <div className="panel documentation">
        
        <TextFileViewer taskId="smtp" /> 
      </div>
    </>
  );
}