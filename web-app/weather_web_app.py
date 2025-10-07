#! /usr/bin/env nix-shell
#! nix-shell -i python3 -p python3Packages.flask python3Packages.pandas python3Packages.matplotlib 
"""  HOW TO HOST PANDAS AND MATPLOTLIB ONLINE TEMPLATE"""

#Flask imports
from flask import Flask, render_template, send_file, make_response, url_for, Response

#Pandas and Matplotlib
import pandas as pd
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from datetime import datetime

#other requirements
import io

#Data imports

import pandas as pd

headers = ['time', 't', 'p']
dtypes = {'t': 'float64', 'p': 'float64'}
parse_dates = ['time']
data = pd.read_csv('./data.log', sep=',', header=None, names=headers,
                   dtype=dtypes, parse_dates=parse_dates, date_format='%Y-%m-%d %H:%M:%S')

app = Flask(__name__)

#Pandas Page
@app.route('/')
@app.route('/pandas', methods=("POST", "GET"))
def GK():
    return render_template('pandas.html',
                           PageTitle = "Pandas",
                           table=[data.to_html(classes='data', index = False)], titles= data.columns.values)


#Matplotlib page
@app.route('/matplot', methods=("POST", "GET"))
def mpl():
    return render_template('matplot.html',
                           PageTitle = "Matplotlib")


@app.route('/plot.png')
def plot_png():
    fig = create_figure()
    output = io.BytesIO()
    FigureCanvas(fig).print_png(output)
    return Response(output.getvalue(), mimetype='image/png')

def create_figure():
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(12,16))

    # data.plot('time', 'humid', ax=axes[0], grid=True, label="Humidity [%]")
    data.plot('time', 'p', ax=axes[0], grid=True, label="Pressure [hPa]", color='g')
    data.plot('time', 't', ax=axes[1], grid=True, label="Temperature [C]", color='r')


    return fig


if __name__ == '__main__':
    app.run(debug = True)
