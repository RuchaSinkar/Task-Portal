export default function PageHeader({ title, subtitle }) {
  return (
    <div className="page-header">
      <p className="eyebrow">TASK WORKSPACE</p>
      <h1>{title}</h1>
      <p>{subtitle}</p>
    </div>
  );
}