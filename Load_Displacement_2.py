import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

file_path = os.path.join("csv_export", "Test 032.csv")
df = pd.read_csv(file_path)

# 숫자 변환 + 유효값 필터
x = pd.to_numeric(df["Displacement Into Surface"], errors="coerce")
y = pd.to_numeric(df["Load On Sample"], errors="coerce")
mask = np.isfinite(x) & np.isfinite(y)
x = x[mask]; y = y[mask]

# 1) X축 정렬 (중요!)
order = np.argsort(x)
x = x.values[order]
y = y.values[order]

# 2) 이동평균(또는 이동중앙값)으로 스무딩
#    window 크기는 데이터 수에 맞춰 조절 (예: 11, 21, 51 등 홀수 권장)
window = 31
y_smooth = pd.Series(y).rolling(window=window, center=True, min_periods=1).mean().to_numpy()
# y_smooth = pd.Series(y).rolling(window=window, center=True, min_periods=1).median().to_numpy()  # 노이즈가 거칠면 median도 좋음

plt.figure(figsize=(8,6))
plt.plot(x, y_smooth, linestyle='-')  # 점 없이 선만
plt.xlabel("Displacement (nm)")
plt.ylabel("Load On Sample (mN)")
plt.title("Load vs Displacement (Smoothed)")
plt.grid(True)
plt.show()
