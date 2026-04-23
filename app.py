from flask import Flask, request, render_template
from src.calculating import ResultCalc
from src.plotting import AsdqChart

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    responses = request.form.to_dict()
    
    results = ResultCalc.result(responses)

    file_name = AsdqChart.create_chart(results['scores_list'])

    return render_template(
        'index.html',
        chart=file_name,
        scores=results
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
