import pandas as pd
import os
base = 'app/stage2/datasets'
for fn in sorted(os.listdir(base)):
    path = os.path.join(base, fn)
    if fn.endswith('.csv'):
        df = pd.read_csv(path)
        print('FILE', fn, 'ROWS', len(df), 'COLUMNS', list(df.columns)[:10])
        print(df.head(3).to_dict(orient='records'))
    else:
        print('FILE', fn, 'TYPE', os.path.splitext(fn)[1])
