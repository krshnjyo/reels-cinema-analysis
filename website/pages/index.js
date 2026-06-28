import Head from "next/head";

const countries = ["India", "USA", "UK", "France", "South Korea", "Japan"];

const methods = [
  {
    title: "Data preparation",
    text: "Clean prototype country-year and movie-level inputs for analysis."
  },
  {
    title: "Feature engineering",
    text: "Create short-form, spectacle, story-driven, and cinema-share indicators."
  },
  {
    title: "Exploratory data analysis",
    text: "Compare country patterns, yearly trends, and pre/post period summaries."
  },
  {
    title: "Correlation analysis",
    text: "Measure associations between short-form interest and cinema indicators."
  },
  {
    title: "Sensitivity analysis",
    text: "Compare alternate spectacle-scoring definitions for robustness."
  },
  {
    title: "Report generation",
    text: "Export reproducible charts, processed tables, Markdown, and PDF outputs."
  }
];

const features = [
  "short_form_index",
  "spectacle_cinema_index",
  "story_driven_index",
  "mass_cinema_share",
  "story_cinema_share"
];

const figures = [
  {
    src: "/figures/short_form_interest_by_country.png",
    caption: "Short-form video interest by country"
  },
  {
    src: "/figures/mass_cinema_share_by_country.png",
    caption: "Average mass cinema share by country"
  },
  {
    src: "/figures/story_driven_share_by_country.png",
    caption: "Average story-driven cinema share by country"
  },
  {
    src: "/figures/spectacle_cinema_trend.png",
    caption: "Year-wise spectacle cinema index trend"
  },
  {
    src: "/figures/correlation_heatmap.png",
    caption: "Correlation heatmap for engineered indicators"
  },
  {
    src: "/figures/shortform_vs_spectacle_scatter.png",
    caption: "Short-form index versus spectacle cinema index"
  },
  {
    src: "/figures/pre_post_comparison.png",
    caption: "Pre/post comparison: 2015-2019 versus 2020-2025"
  },
  {
    src: "/figures/sensitivity_analysis.png",
    caption: "Sensitivity analysis across spectacle-scoring definitions"
  }
];

const limitations = [
  "Prototype/synthetic data",
  "Association, not causation",
  "Cinema preference is difficult to measure directly",
  "Public data sources may have coverage limitations",
  "Genre classification can be subjective"
];

const futureWork = [
  "Replace prototype data with real IMDb/TMDB data",
  "Add Google Trends data",
  "Add country-specific box-office data",
  "Improve genre and franchise classification",
  "Expand to more countries",
  "Add stronger statistical modeling"
];

function hideMissingFigure(event) {
  const card = event.currentTarget.closest("[data-figure-card]");
  if (card) {
    card.style.display = "none";
  }
}

export default function Home() {
  return (
    <>
      <Head>
        <title>From Reels to Mass Cinema</title>
        <meta
          name="description"
          content="A personal data science portfolio project report website for From Reels to Mass Cinema."
        />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>

      <main>
        <section className="hero">
          <div className="shell heroShell">
            <p className="eyebrow">A Personal Data Science Portfolio Project</p>
            <h1>From Reels to Mass Cinema</h1>
            <p className="heroText">
              A cross-country analysis exploring associations between short-form
              video interest and cinema consumption patterns using a reproducible
              data science workflow.
            </p>
            <div className="buttonRow">
              <a className="button buttonPrimary" href="/final_report.pdf" download>
                Download Report
              </a>
              <a
                className="button buttonSecondary"
                href="https://github.com/krshnjyo/reels-cinema-analysis"
                target="_blank"
                rel="noreferrer"
              >
                View GitHub
              </a>
            </div>
          </div>
        </section>

        <section className="section">
          <div className="shell twoColumn">
            <div>
              <p className="sectionLabel">Project Overview</p>
              <h2>Clear analysis, cautious interpretation.</h2>
            </div>
            <div className="copyBlock">
              <p>
                This is a personal data science portfolio project. The current
                version uses prototype/synthetic data and studies association,
                not causation.
              </p>
              <p>
                The Jupyter Notebook remains available in the GitHub repository
                as proof of the analysis workflow. This website is only the
                public-facing presentation layer for the report.
              </p>
            </div>
          </div>
        </section>

        <section className="section borderedSection">
          <div className="shell">
            <p className="sectionLabel">Research Question</p>
            <blockquote>
              Is short-form video interest associated with increased audience
              preference for spectacle-driven or mass cinema across countries?
            </blockquote>
          </div>
        </section>

        <section className="section">
          <div className="shell">
            <div className="sectionHeader">
              <p className="sectionLabel">Countries Analyzed</p>
              <h2>Six cinema markets in the prototype dataset.</h2>
            </div>
            <div className="tagGrid">
              {countries.map((country) => (
                <span className="tag" key={country}>
                  {country}
                </span>
              ))}
            </div>
          </div>
        </section>

        <section className="section">
          <div className="shell">
            <div className="sectionHeader">
              <p className="sectionLabel">Methodology</p>
              <h2>A reproducible workflow from data preparation to report output.</h2>
            </div>
            <div className="cardGrid">
              {methods.map((method) => (
                <article className="card" key={method.title}>
                  <h3>{method.title}</h3>
                  <p>{method.text}</p>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section className="section compactSection">
          <div className="shell">
            <div className="sectionHeader">
              <p className="sectionLabel">Engineered Features</p>
              <h2>Core indicators used in the analysis.</h2>
            </div>
            <div className="featureList">
              {features.map((feature) => (
                <code key={feature}>{feature}</code>
              ))}
            </div>
          </div>
        </section>

        <section className="section">
          <div className="shell">
            <div className="sectionHeader">
              <p className="sectionLabel">Visualizations</p>
              <h2>Selected charts from the report.</h2>
            </div>
            <div className="figureGrid">
              {figures.map((figure) => (
                <figure className="figureCard" data-figure-card key={figure.src}>
                  <img src={figure.src} alt={figure.caption} onError={hideMissingFigure} />
                  <figcaption>{figure.caption}</figcaption>
                </figure>
              ))}
            </div>
          </div>
        </section>

        <section className="section borderedSection">
          <div className="shell threeColumn">
            <div>
              <p className="sectionLabel">Key Findings</p>
              <h2>Prototype results should be read as workflow evidence.</h2>
            </div>
            <div className="statementList">
              <p>
                The current version demonstrates a reproducible workflow for
                comparing short-form interest and cinema preference indicators.
              </p>
              <p>
                Since the dataset is prototype/synthetic, findings should be
                interpreted as a workflow demonstration.
              </p>
              <p>
                Real-world conclusions require real IMDb, TMDB, Google Trends,
                and box-office datasets.
              </p>
            </div>
          </div>
        </section>

        <section className="section">
          <div className="shell splitLists">
            <div>
              <p className="sectionLabel">Limitations</p>
              <h2>What this version cannot claim.</h2>
              <ul>
                {limitations.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
            <div>
              <p className="sectionLabel">Future Work</p>
              <h2>How the project can become stronger.</h2>
              <ul>
                {futureWork.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
          </div>
        </section>

        <section className="section downloadSection">
          <div className="shell downloadBox">
            <p className="sectionLabel">Download Report</p>
            <h2>Read the full PDF report.</h2>
            <p>
              The report includes the methodology, engineered features,
              sensitivity analysis, limitations, and future real-data upgrade
              plan.
            </p>
            <a className="button buttonPrimary" href="/final_report.pdf" download>
              Download PDF Report
            </a>
          </div>
        </section>
      </main>
    </>
  );
}
