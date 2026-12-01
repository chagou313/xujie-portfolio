# Xu Jie · Portfolio

A personal portfolio site built with Streamlit: my internships, projects and how my skills grew, shown through dashboards-style pages, diagrams and photos.

**Live site: <https://xujie-portfolio.streamlit.app/>**
<sub>Streamlit Community Cloud puts idle apps to sleep; if you see a wake-up screen, click the button and wait a few seconds.</sub>

![Home page](docs/hero.png)

## What’s inside

| Page | Content |
| --- | --- |
| Experience | NIO (data warehouse SQL, 20+ BI dashboards, a 180-day lead funnel, an LLM system that scores test-drive explanations), Ricoh (Excel KPI models, Power BI), Hero Esports |
| Projects | [Dance heritage platform](https://github.com/chagou313/DanceDjangoProject) (Django, PostgreSQL, knowledge graph, recommender, Qwen API), [Mangowit](https://github.com/chagou313/mangowit) (Django, Neo4j), Nestlé CEO Challenge |
| Growth map | Five skill lines across six experiences |
| Journey | Timeline from 2022 to 2027 |
| About | Toolbox, education, activities |

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

The site is deployed on [Streamlit Community Cloud](https://share.streamlit.io) from the `main` branch, with `app.py` as the main file. Every push to `main` redeploys it automatically.

## Stack

Python, Streamlit, Plotly, Graphviz. Fonts: Bricolage Grotesque and IBM Plex Sans (SIL Open Font License), embedded from `assets/fonts`.
