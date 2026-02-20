from flask import Flask, render_template_string
import json

app = Flask(__name__)

HTML = """
<h1>Painel de Auditoria</h1>
<table border="1">
<tr>
<th>Data</th>
<th>Execução</th>
<th>Admin</th>
<th>Nível</th>
<th>Mensagem</th>
</tr>
{% for log in logs %}
<tr>
<td>{{log.timestamp}}</td>
<td>{{log.execution_id}}</td>
<td>{{log.admin_user}}</td>
<td>{{log.nivel}}</td>
<td>{{log.mensagem}}</td>
</tr>
{% endfor %}
</table>
"""

@app.route("/")
def index():
    logs = []
    with open("logs/auditoria.json", "r", encoding="utf-8") as f:
        for linha in f:
            logs.append(json.loads(linha))
    return render_template_string(HTML, logs=logs)

if __name__ == "__main__":
    app.run(debug=True)