type FeatureImpact = {
  feature: string;
  importance: number;
};

const formatLabel = (label: string) =>
  label
    .replaceAll("_", " ")
    .replace(/\b\w/g, (char) => char.toUpperCase());

export function FeatureImpactChart({ items }: { items: FeatureImpact[] }) {
  return (
    <section className="card">
      <div className="section-heading">
        <h2>Feature Impact</h2>
        <p>Higher values indicate stronger influence on the model prediction.</p>
      </div>
      <div className="impact-list">
        {items.length === 0 ? (
          <p>No feature impact data available yet.</p>
        ) : (
          items.map((item) => (
            <div className="impact-row" key={item.feature}>
              <div className="impact-copy">
                <span>{formatLabel(item.feature)}</span>
                <strong>{item.importance.toFixed(2)}%</strong>
              </div>
              <div className="impact-bar-shell">
                <div
                  className="impact-bar-fill"
                  style={{ width: `${Math.min(item.importance, 100)}%` }}
                />
              </div>
            </div>
          ))
        )}
      </div>
    </section>
  );
}

