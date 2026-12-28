
import json
import html
from pathlib import Path
from datetime import datetime


class TrajectoryViewer:

    def __init__(self, trajectory):
        self.trajectory = trajectory

    def _format_value(self, value):
        """Format values into readable HTML."""

        if isinstance(value, (dict, list)):
            formatted = json.dumps(
                value,
                indent=2,
                ensure_ascii=False,
                default=str
            )

            return f"""
                <pre class="json-block">
                    <code>{html.escape(formatted)}</code>
                </pre>
            """

        return f"""
            <div class="text-block">
                {html.escape(str(value))}
            </div>
        """

    def _get_step_data(self, step):
        """Support both dictionaries and objects."""

        if isinstance(step, dict):
            return step

        return vars(step)

    def _render_step(self, index, step):

        data = self._get_step_data(step)

        answer = data.get("answer")
        action = data.get("action")
        reasoning = data.get("reasoning")
        tool_call = data.get("tool_call")

        if answer:
            kind = "Final Answer"
            icon = "check-circle"
            status = "success"

        elif action or tool_call:
            kind = "Tool Execution"
            icon = "wrench"
            status = "tool"

        else:
            kind = "Thinking"
            icon = "brain"
            status = "thinking"

        fields = ""

        for key, value in data.items():

            if value is None or value == "":
                continue

            if key == "answer":
                continue

            label = html.escape(key.replace("_", " ").title())

            fields += f"""
                <div class="data-section">
                    <div class="field-label">{label}</div>
                    {self._format_value(value)}
                </div>
            """

        if answer:
            fields += f"""
                <div class="data-section">
                    <div class="field-label">Final Answer</div>
                    <div class="answer-block">
                        {self._format_value(answer)}
                    </div>
                </div>
            """

        return f"""
            <details class="step-card" open>
                <summary class="step-header">

                    <div class="step-left">
                        <span class="step-number">{index:02}</span>

                        <div>
                            <div class="step-title">
                                {html.escape(kind)}
                            </div>
                            <div class="step-subtitle">
                                {html.escape(str(data.get("name", "")))}
                            </div>
                        </div>
                    </div>

                    <span class="status-dot {status}"></span>

                </summary>

                <div class="step-content">
                    {fields}
                </div>
            </details>
        """

    def _render_run(self, index, run):

        query = self._format_value(run.get("query", "Unknown query"))

        steps = run.get("steps", [])

        rendered_steps = "".join(
            self._render_step(i, step)
            for i, step in enumerate(steps, start=1)
        )

        return f"""
            <section class="run-section">

                <details class="run-card" open>

                    <summary class="run-header">

                        <div class="run-title">
                            <span class="run-icon">◈</span>

                            <div>
                                <h3>Run #{index:03}</h3>
                                <span>{len(steps)} execution steps</span>
                            </div>
                        </div>

                        <span class="run-status">COMPLETED</span>

                    </summary>

                    <div class="run-content">

                        <div class="query-section">
                            <div class="section-label">
                                USER QUERY
                            </div>

                            {query}
                        </div>

                        <div class="timeline">
                            <div class="section-label">
                                EXECUTION TIMELINE
                            </div>

                            {rendered_steps}
                        </div>

                    </div>

                </details>

            </section>
        """

    def _render_html(self):

        runs = self.trajectory.runs

        total_runs = len(runs)

        total_steps = sum(
            len(run.get("steps", []))
            for run in runs
        )

        rendered_runs = "".join(
            self._render_run(index, run)
            for index, run in enumerate(runs, start=1)
        )

        generated_at = datetime.now().strftime(
            "%d %b %Y, %H:%M:%S"
        )

        return f"""<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Agent Observatory</title>

<style>

:root {{
    --bg: #0b1120;
    --panel: #111827;
    --panel-hover: #172033;
    --border: #263449;
    --text: #e5e7eb;
    --muted: #94a3b8;
    --blue: #60a5fa;
    --green: #34d399;
    --purple: #a78bfa;
}}

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: Inter, "Segoe UI", sans-serif;
    line-height: 1.6;
}}

.container {{
    max-width: 1100px;
    margin: 0 auto;
    padding: 40px 24px;
}}

.navbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 30px;
    border-bottom: 1px solid var(--border);
}}

.brand {{
    display: flex;
    align-items: center;
    gap: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    font-size: 14px;
}}

.brand-icon {{
    color: var(--blue);
    font-size: 25px;
}}

.header {{
    margin: 45px 0 30px;
}}

.eyebrow {{
    color: var(--blue);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}}

h1 {{
    font-size: 34px;
    margin: 8px 0;
}}

.subtitle {{
    color: var(--muted);
    font-size: 14px;
}}

.status-badge {{
    background: rgba(52, 211, 153, 0.1);
    color: var(--green);
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
}}

.stats {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 30px 0;
}}

.stat-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
}}

.stat-value {{
    font-size: 27px;
    font-weight: 700;
}}

.stat-label {{
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 1px;
    margin-top: 5px;
}}

.section-label {{
    color: var(--muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 12px;
}}

.run-section {{
    margin-top: 30px;
}}

.run-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    overflow: hidden;
}}

.run-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px;
    cursor: pointer;
    list-style: none;
}}

.run-header::-webkit-details-marker,
.step-header::-webkit-details-marker {{
    display: none;
}}

.run-header:hover,
.step-header:hover {{
    background: var(--panel-hover);
}}

.run-title {{
    display: flex;
    align-items: center;
    gap: 14px;
}}

.run-icon {{
    font-size: 25px;
    color: var(--blue);
}}

.run-title h3 {{
    margin: 0;
    font-size: 15px;
}}

.run-title span {{
    color: var(--muted);
    font-size: 12px;
}}

.run-status {{
    color: var(--green);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
}}

.run-content {{
    padding: 0 20px 25px;
}}

.query-section {{
    padding: 20px;
    background: #0b1120;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-bottom: 30px;
}}

.timeline {{
    border-left: 2px solid var(--border);
    margin-left: 12px;
    padding-left: 22px;
}}

.step-card {{
    background: #0b1120;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin: 15px 0;
    overflow: hidden;
    position: relative;
}}

.step-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px;
    cursor: pointer;
    list-style: none;
}}

.step-left {{
    display: flex;
    align-items: center;
    gap: 14px;
}}

.step-number {{
    background: #1e3a5f;
    color: var(--blue);
    width: 34px;
    height: 34px;
    display: grid;
    place-items: center;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
}}

.step-title {{
    font-size: 13px;
    font-weight: 600;
}}

.step-subtitle {{
    color: var(--muted);
    font-size: 11px;
}}

.status-dot {{
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--muted);
}}

.status-dot.success {{
    background: var(--green);
}}

.status-dot.tool {{
    background: var(--purple);
}}

.status-dot.thinking {{
    background: var(--blue);
}}

.step-content {{
    border-top: 1px solid var(--border);
    padding: 18px;
}}

.data-section {{
    margin-bottom: 20px;
}}

.data-section:last-child {{
    margin-bottom: 0;
}}

.field-label {{
    color: var(--muted);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 8px;
}}

.text-block {{
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    font-size: 13px;
    line-height: 1.7;
}}

.json-block {{
    background: #080d18;
    padding: 15px;
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow-x: auto;
    margin: 0;
}}

.json-block code {{
    color: #93c5fd;
    font-family: Consolas, monospace;
    font-size: 12px;
    white-space: pre;
}}

.answer-block {{
    background: rgba(52, 211, 153, 0.06);
    border: 1px solid rgba(52, 211, 153, 0.2);
    border-radius: 8px;
    padding: 15px;
}}

.answer-block .text-block {{
    color: var(--green);
    font-weight: 600;
}}

.footer {{
    border-top: 1px solid var(--border);
    margin-top: 50px;
    padding-top: 20px;
    color: var(--muted);
    font-size: 11px;
    display: flex;
    justify-content: space-between;
}}

@media (max-width: 600px) {{
    .container {{
        padding: 24px 14px;
    }}

    .stats {{
        grid-template-columns: 1fr;
    }}

    h1 {{
        font-size: 27px;
    }}

    .footer {{
        flex-direction: column;
        gap: 8px;
    }}
}}

</style>
</head>

<body>

<div class="container">

    <nav class="navbar">
        <div class="brand">
            <span class="brand-icon">◈</span>
            AGENT OBSERVATORY
        </div>

        <span class="status-badge">● EXECUTION LOG</span>
    </nav>

    <header class="header">

        <div class="eyebrow">DEVELOPMENT / OBSERVABILITY</div>

        <h1>Agent Execution</h1>

        <div class="subtitle">
            Inspect your agent's execution history, LLM responses and actions.
        </div>

    </header>

    <section class="stats">

        <div class="stat-card">
            <div class="stat-value">{total_runs}</div>
            <div class="stat-label">TOTAL RUNS</div>
        </div>

        <div class="stat-card">
            <div class="stat-value">{total_steps}</div>
            <div class="stat-label">TOTAL STEPS</div>
        </div>

        <div class="stat-card">
            <div class="stat-value" style="color:var(--green)">
                COMPLETED
            </div>
            <div class="stat-label">EXECUTION STATUS</div>
        </div>

    </section>

    <div class="section-label">EXECUTION HISTORY</div>

    {rendered_runs if rendered_runs else
    '<div class="stat-card">No execution history available yet.</div>'}

    <footer class="footer">
        <span>AGENT OBSERVATORY · LOCAL DEVELOPMENT</span>
        <span>Generated {generated_at}</span>
    </footer>

</div>

</body>
</html>
"""

    def save_html(self, filename="trajectory.html"):

        html_content = self._render_html()

        path = Path(filename).resolve()

        path.write_text(
            html_content,
            encoding="utf-8"
        )

        print(f"Trajectory viewer saved: {path}")

        return path
