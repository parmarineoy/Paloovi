from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Palo-oven konfiguraattori</title>
</head>
<body>
    <h1>Palo-oven tuotekonfiguraattori</h1>
    <form method="post">
        Leveys (mm): <input type="number" name="leveys" required><br>
        Korkeus (mm): <input type="number" name="korkeus" required><br>
        Paloluokka:
        <select name="paloluokka">
            <option value="EI30">EI30</option>
            <option value="EI60">EI60</option>
            <option value="EI120">EI120</option>
        </select><br>
        Materiaali:
        <select name="materiaali">
            <option value="teräs">Teräs</option>
            <option value="alumiini">Alumiini</option>
            <option value="puu">Puu</option>
        </select><br>
        Lasiaukko:
        <select name="lasiaukko">
            <option value="True">Kyllä</option>
            <option value="False">Ei</option>
        </select><br>
        Lukitus:
        <select name="lukitus">
            <option value="mekaaninen">Mekaaninen</option>
            <option value="sähköinen">Sähköinen</option>
        </select><br><br>
        <input type="submit" value="Konfiguroi">
    </form>

    {% if konfiguraatio %}
        <h2>Konfiguraatio</h2>
        <ul>
            <li>Mitat: {{ konfiguraatio['leveys'] }} x {{ konfiguraatio['korkeus'] }} mm</li>
            <li>Paloluokka: {{ konfiguraatio['paloluokka'] }}</li>
            <li>Materiaali: {{ konfiguraatio['materiaali'] }}</li>
            <li>Lasiaukko: {{ 'Kyllä' if konfiguraatio['lasiaukko'] else 'Ei' }}</li>
            <li>Lukitus: {{ konfiguraatio['lukitus'] }}</li>
        </ul>

        {% if virheet %}
            <h3>⚠️ Yhteensopivuusongelmat:</h3>
            <ul>
            {% for virhe in virheet %}
                <li>{{ virhe }}</li>
            {% endfor %}
            </ul>
        {% else %}
            <p>✅ Konfiguraatio on yhteensopiva.</p>
        {% endif %}
    {% endif %}
</body>
</html>
"""

def tarkista_yhteensopivuus(konfig):
    virheet = []
    if konfig['paloluokka'] == "EI120" and konfig['lasiaukko']:
        virheet.append("EI120 ei sallittu lasiaukon kanssa.")
    if konfig['materiaali'] == "puu" and konfig['paloluokka'] == "EI120":
        virheet.append("Puu ei sovellu EI120-luokan palo-oveksi.")
    if konfig['lukitus'] == "sähköinen" and konfig['materiaali'] == "puu":
        virheet.append("Sähköinen lukitus ei tuettu puuovessa.")
    return virheet

@app.route('/', methods=['GET', 'POST'])
def konfiguraattori():
    konfiguraatio = None
    virheet = []
    if request.method == 'POST':
        konfiguraatio = {
            'leveys': int(request.form['leveys']),
            'korkeus': int(request.form['korkeus']),
            'paloluokka': request.form['paloluokka'],
            'materiaali': request.form['materiaali'],
            'lasiaukko': request.form['lasiaukko'] == 'True',
            'lukitus': request.form['lukitus']
        }
        virheet = tarkista_yhteensopivuus(konfiguraatio)
    return render_template_string(HTML_TEMPLATE, konfiguraatio=konfiguraatio, virheet=virheet)

if __name__ == '__main__':
    app.run(debug=True)
