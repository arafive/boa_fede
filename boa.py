
import collections

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

def f_check_duplicati(a):
    """Controlla se nel dataframe ci sono dei duplicati.
    
    Parameters
    ----------
    a : pandas.core.frame.DataFrame

    """
    indici = [str(x) for x in a.index.tolist()]
    duplicati = [x for x, conteggio in collections.Counter(indici).items() if conteggio > 1]
    
    assert not duplicati, f'Indici duplicati: {duplicati}'
    
# %%

cartella_lavoro = '/run/media/daniele.carnevale/Daniele2TB/test/boa_fede'

df = pd.read_excel(f'{cartella_lavoro}/boacmtestvero.xlsx', engine='openpyxl')
df = df.drop('CODE', axis=1)

df = df.set_index('DTRF')
df.index = pd.to_datetime(df.index)
df.index.name = ''

### Controllo dei duplicati
# f_check_duplicati(df)

df = df[df['ALTEZZA_ONDA'] != 0]
df = df[~df.index.duplicated(keep='first')]
df = df.reindex(pd.date_range(df.index[0], df.index[-1], freq='30min'), fill_value=np.nan)

df['ALTEZZA_ONDA'].plot(lw=0.5)
plt.show()
plt.close()

print('\n\nDone.')
