import pandas as pd
data={'name': ['steve','mike','james','kevin'],
      'maths':[45,78,56,89],
      'science':[67,89,45,78],
      'english':[78,56,89,45]}
df=pd.DataFrame(data)
print(df)
print("\n")
df['average']=(df['maths']+df['science']+df['english'])/3
print(df)
top_student=df['average'].max()
print("\n")
print("top student average is:",top_student)