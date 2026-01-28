import json
import pandas as pd

# load json
with open('data.json', 'r') as f:
    data = json.load(f)

# conversation
df = pd.DataFrame(list(data.items()),columns=['name', 'url'])
df.to_excel('data.xlsx', index=False)
print("Done")