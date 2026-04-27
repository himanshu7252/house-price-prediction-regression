type MetricsResponse = {
  best_model: string;
  best_metrics: {
    mae: number;
    rmse: number;
    r2: number;
  };
};

const formatCurrency = (value: number) =>
  new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value);

export function MetricCards({ metrics }: { metrics: MetricsResponse | null }) {
  if (!metrics) {
    return (
      <section className="card">
        <h2>Model Performance</h2>
        <p>Waiting for backend metrics...</p>
      </section>
    );
  }

  const cards = [
    {
      label: "Best Model",
      value: metrics.best_model,
      tone: "tone-primary",
    },
    {
      label: "MAE",
      value: formatCurrency(metrics.best_metrics.mae),
      tone: "tone-cool",
    },
    {
      label: "RMSE",
      value: formatCurrency(metrics.best_metrics.rmse),
      tone: "tone-warm",
    },
    {
      label: "R2 Score",
      value: metrics.best_metrics.r2.toFixed(3),
      tone: "tone-neutral",
    },
  ];

  return (
    <section className="metrics-grid">
      {cards.map((card) => (
        <article className={`metric-card ${card.tone}`} key={card.label}>
          <span className="metric-label">{card.label}</span>
          <strong className="metric-value">{card.value}</strong>
        </article>
      ))}
    </section>
  );
}

