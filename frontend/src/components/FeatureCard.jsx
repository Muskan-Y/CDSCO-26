export default function FeatureCard({ title, icon, active, onClick }) {
  return (
    <div
      className={`card ${active ? "active" : ""}`}
      onClick={onClick}
    >
      <h3>{icon} {title}</h3>
      <p>Click to activate</p>
    </div>
  );
}