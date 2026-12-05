import pandas as pd

n = int(input())
records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append({"Name": name, "Marks": int(marks), "Attendance": int(attendance)})

df = pd.DataFrame(records)

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True]).reset_index(drop=True)

if len(eligible) == 0:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print(f"Total Eligible: {len(eligible)}")   