import styles from './Home.module.css';

const trends = [
  {
    title: 'Multimodal intelligence',
    text:
      'Unified reasoning across imaging, genomics, EHRs, and real-time patient signals for richer clinical context.',
  },
  {
    title: 'Edge + cloud hybrid',
    text:
      'Low-latency inference at the bedside with resilient, auditable cloud coordination.',
  },
  {
    title: 'Federated learning',
    text:
      'Privacy-preserving training across institutions with continual model updates.',
  },
];

const strategies = [
  'Interoperable workflows that plug directly into clinical routines.',
  'Rigorous validation, monitoring, and drift response across the lifecycle.',
  'Explainable AI layers that surface evidence behind predictions.',
  'Structured training for clinicians and operational teams.',
];

const ethics = [
  {
    title: 'Privacy + ownership',
    text:
      'Clear data stewardship, patient rights, and auditable access trails across all modalities.',
  },
  {
    title: 'Bias + equity',
    text:
      'Bias audits, representative data strategies, and ongoing fairness checkpoints.',
  },
  {
    title: 'Transparency',
    text:
      'Explainability, model cards, and traceable decision pathways.',
  },
  {
    title: 'Consent + liability',
    text:
      'Patient-centered consent models and explicit accountability frameworks.',
  },
];

const outcomes = [
  {
    label: 'Accuracy',
    value: 'Higher diagnostic precision with multimodal context.',
  },
  {
    label: 'Confidence',
    value: 'Clinicians trust AI outputs backed by interpretable evidence.',
  },
  {
    label: 'Consistency',
    value: 'Reduced variability through standardized model governance.',
  },
  {
    label: 'Trust',
    value: 'Transparent systems strengthen patient confidence.',
  },
];

function Home() {
  return (
    <main className={styles.page}>
      <section className={styles.hero}>
        <div className={styles.heroCopy}>
          <div className={styles.kicker}>Abstract</div>
          <h1 className={styles.headline}>
            AI diagnostic platforms that scale with integrity.
          </h1>
          <p className={styles.deck}>
            This paper maps the future of AI-driven diagnostics while anchoring
            innovation in responsible governance. We explore how multimodal
            systems, hybrid architectures, and continual learning can deliver
            faster, more reliable clinical decisions without compromising
            privacy, equity, or trust.
          </p>
          <div className={styles.heroActions}>
            <button className={styles.primaryButton} type="button">
              Download full study
            </button>
            <button className={styles.secondaryButton} type="button">
              View key findings
            </button>
          </div>
          <div className={styles.heroFootnote}>
            Governance-first deployment for high-stakes clinical environments.
          </div>
        </div>
        <div className={styles.heroPanel}>
          <div className={styles.panelCard}>
            <div className={styles.panelTitle}>Diagnostic signals</div>
            <div className={styles.panelGrid}>
              <div className={styles.panelItem}>Imaging</div>
              <div className={styles.panelItem}>Genomics</div>
              <div className={styles.panelItem}>EHR</div>
              <div className={styles.panelItem}>Vitals</div>
              <div className={styles.panelItem}>Wearables</div>
              <div className={styles.panelItem}>Pathology</div>
            </div>
            <div className={styles.panelNote}>
              Multimodal fusion unlocks deeper clinical context.
            </div>
          </div>
          <div className={styles.panelHighlight}>
            <div className={styles.panelMetric}>+38%</div>
            <div className={styles.panelLabel}>Estimated reduction in
              diagnostic variability</div>
          </div>
        </div>
      </section>

      <section className={styles.section}>
        <div className={styles.sectionHeader}>
          <h2>Future trends</h2>
          <p>
            Emerging architectures and learning paradigms define the next decade
            of AI-assisted diagnosis.
          </p>
        </div>
        <div className={styles.cardGrid}>
          {trends.map((trend) => (
            <article className={styles.card} key={trend.title}>
              <h3>{trend.title}</h3>
              <p>{trend.text}</p>
            </article>
          ))}
        </div>
      </section>

      <section className={styles.sectionAlt}>
        <div className={styles.sectionHeader}>
          <h2>Implementation strategy</h2>
          <p>
            Practical operating models that keep clinicians at the center while
            AI handles complexity behind the scenes.
          </p>
        </div>
        <div className={styles.strategyGrid}>
          {strategies.map((item) => (
            <div className={styles.strategyItem} key={item}>
              <span className={styles.dot} />
              <p>{item}</p>
            </div>
          ))}
        </div>
      </section>

      <section className={styles.section}>
        <div className={styles.sectionHeader}>
          <h2>Ethical guardrails</h2>
          <p>
            Trustworthy systems demand measurable safeguards throughout the AI
            lifecycle.
          </p>
        </div>
        <div className={styles.ethicsGrid}>
          {ethics.map((item) => (
            <article className={styles.ethicsCard} key={item.title}>
              <div className={styles.ethicsTitle}>{item.title}</div>
              <p>{item.text}</p>
            </article>
          ))}
        </div>
      </section>

      <section className={styles.sectionAlt}>
        <div className={styles.sectionHeader}>
          <h2>Expected outcomes</h2>
          <p>
            The convergence of advanced AI and ethical governance yields tangible
            gains in clinical performance and patient trust.
          </p>
        </div>
        <div className={styles.outcomesGrid}>
          {outcomes.map((item) => (
            <div className={styles.outcomeCard} key={item.label}>
              <div className={styles.outcomeLabel}>{item.label}</div>
              <p>{item.value}</p>
            </div>
          ))}
        </div>
      </section>

      <section className={styles.closing}>
        <div>
          <h2>Responsible AI adoption pathway</h2>
          <p>
            Aligning technical innovation with ethical governance accelerates
            safe adoption of AI diagnostics across healthcare systems.
          </p>
        </div>
        <button className={styles.primaryButton} type="button">
          Schedule a briefing
        </button>
      </section>
    </main>
  );
}

export default Home;
