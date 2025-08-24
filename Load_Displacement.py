import pandas as pd
import matplotlib.pyplot as plt
import os

file_path = os.path.join("csv_export", "Test 013.csv")

# 첫 번째 줄만 건너뜀
df = pd.read_csv(file_path)

# 열 이름 확인 (디버깅용)
print(df.columns)

# 숫자 변환
df["Displacement"] = pd.to_numeric(df["Displacement Into Surface"], errors="coerce")
df["Load"] = pd.to_numeric(df["Load On Sample"], errors="coerce")

# 그래프
plt.figure(figsize=(8,6))
plt.plot(df["Displacement"], df["Load"], linestyle='-', markersize=3)

plt.xlabel("Displacement (nm)")
plt.ylabel("Load On Sample (mN)")
plt.title("Load vs Displacement")
plt.grid(True)

plt.xlim(0, 200)
plt.ylim(0,2)
plt.show()
