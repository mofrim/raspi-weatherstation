import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set()
sns.set_context("paper")

headers = ['time', 'temp', 'p']
dtypes = {'time': 'str', 'temp': 'float', 'p': 'float'}
parse_dates = ['time']

data = pd.read_csv('./data.log', sep=',', header=None, names=headers, dtype=dtypes, parse_dates=parse_dates )
fig, axes = plt.subplots(2, 1, sharex=True, figsize=(12,16), tight_layout=True)

data.plot('time', 'temp', ax=axes[0], grid=True, label="Temperature $[^\circ C]$")
pplot = data.plot('time', 'p', ax=axes[1], grid=True,
          label="Pressure [hPa]", color='g')
ylables = ['{:.2f}'.format(x) for x in pplot.get_yticks()]
pplot.set_yticklabels(ylables)

plt.show()
