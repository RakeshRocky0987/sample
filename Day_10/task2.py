import pandas as pd

def convert_to_uppercase(df):
    return df.applymap(lambda x: x.upper() if isinstance(x, str) else x)

# Example
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "City": ["Hyderabad", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

print(convert_to_uppercase(df))