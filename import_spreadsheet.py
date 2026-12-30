import pandas as pd

spreadsheet = pd.read_excel("../planning.xlsx", sheet_name= "questions", index_col= 0)
print(spreadsheet)

spreadsheet.to_csv("question_spreadsheet.xlsx")