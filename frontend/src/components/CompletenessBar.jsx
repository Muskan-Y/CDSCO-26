export default function CompletenessBar({ percentage }) {
  if (percentage === undefined) return null;

  return (
    <div>
      <h4>Completeness Score</h4>
      <progress value={percentage} max="100" />
      <span> {percentage}%</span>
    </div>
  );
}