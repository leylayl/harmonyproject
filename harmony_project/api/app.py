import os
from flask import Flask, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, '..', 'templates'),
    static_folder=os.path.join(BASE_DIR, '..', 'static'),
)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/second')
def second():
    return render_template('page2.html')

@app.route('/page3')
def page3():
    return render_template('page3.html')

@app.route('/articles1')
def articles1():
    return render_template('articles1.html')

@app.route('/articles')
def articles():
    return render_template('articles1.html')

@app.route('/articles3')
def articles3():
    return render_template('articles3.html')

@app.route('/stop_thoughts')
def stop_thoughts():
    return render_template('articles2.html')


@app.route('/articles1_4')
def articles1_4():
    return render_template('articles1_4.html')

@app.route('/articles1_5')
def articles1_5():
    return render_template('articles1_5.html')

@app.route('/articles1_6')
def articles1_6():
    return render_template('articles1_6.html')

@app.route('/articles1_3')
def articles1_3():
    return render_template('articles1_3.html')

@app.route('/practics')
def practics():
    return render_template('practics.html')

@app.route('/abtme')
def abtme():
    return render_template('abtme.html')

if __name__ == '__main__':
    app.run(debug=True)
