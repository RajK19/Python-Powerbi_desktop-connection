import clr  # pythonnet
import sys
import os
import pandas as pd

# Add the ADOMD.NET path
adomd_path = r"C:\Program Files (x86)\Microsoft.NET\ADOMD.NET\130"
sys.path.append(adomd_path)
clr.AddReference(os.path.join(adomd_path, "Microsoft.AnalysisServices.AdomdClient.dll"))

from Microsoft.AnalysisServices.AdomdClient import AdomdConnection, AdomdCommand

# Connect to tabular model
model_name = '79ce6bca-6973-4261-ac93-9b552504dd6b'
port_number = 'localhost:49850'
connection_string = f'Provider=MSOLAP;Data Source={port_number};Catalog={model_name};'

conn = AdomdConnection(connection_string)
conn.Open()

dax_query = "EVALUATE Daily"
cmd = AdomdCommand(dax_query, conn)
reader = cmd.ExecuteReader()

# Read into pandas dataframe
columns = [reader.GetName(i) for i in range(reader.FieldCount)]
rows = []

while reader.Read():
    rows.append([reader[i] for i in range(reader.FieldCount)])

df = pd.DataFrame(rows, columns=columns)

reader.Close()
conn.Close()

print(df.head(50))

data = df
print(data.head(20))