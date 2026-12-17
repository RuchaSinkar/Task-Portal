
import PageHeader from "../components/PageHeader";
import TextFileViewer from "../components/TextFileViewer";

export default function PowerAutomateAndBot() {
  return (
    <>
      <PageHeader
        title="Power Automate & Bot Development"
        subtitle="Learn desktop automation, cloud flows, and conversational bot development."
      />

      <div className="panel documentation">
        <TextFileViewer taskId="powerautomateandbot" />
      </div>
    </>
  );
}
