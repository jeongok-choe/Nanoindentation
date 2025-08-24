import pandas as pd
import math
import sympy as sp
from pathlib import Path

#---------------------------------------------------------------------------------------

file_path =r'C:\Users\jeong\OneDrive\Desktop\Nanoindentation\0516_50nm_indents.xls'
xls = pd.ExcelFile(file_path, engine="xlrd")
print(xls.sheet_names)

out_dir = 'C:/Users/jeong/OneDrive/Desktop/Nanoindentation/csv_export'
csv_dir = Path(r'C:/Users/jeong/OneDrive/Desktop/Nanoindentation/csv_export')
for sheet in xls.sheet_names:
    if sheet.startswith("Test"):
        df = pd.read_excel(file_path, sheet_name=sheet, engine="xlrd")
        df.to_csv(rf'{out_dir}/{sheet}.csv', index=False)
#----------------------------------------------------------------------------------------
def main():
    results = []
    for csv_path in sorted(csv_dir.glob("*.csv")):
        try:
            Hardness = compute_val_from_csv(csv_path)
            Hardness_Gpa = Hardness / 1e9
            print(f"{csv_path.stem} : {Hardness_Gpa:.4f} Gpa")
            results.append({
                "Test": csv_path.stem,
                "Modulus" : f"{Hardness_Gpa:.4f} Gpa"
            })
        except Exception as e:
            print("sorry")
    if results:
        summary_path = csv_dir / "hardness_summary_2.csv"
        pd.DataFrame(results).to_csv(summary_path, index=False)

#------------------------------------------------------------------------------------------
def compute_val_from_csv(csv_path: Path):
    df = pd.read_csv(csv_path)
    # print(df)
    target_row = df[df.iloc[:,0].astype(str).str.contains("Unload From Peak Segment Type", na=False)].index[0]
    target_row_height = df[df.iloc[:,0].astype(str).str.contains("Hold Segment Type", na=False)].index[0]
    # print(target_row)
    next_row = target_row + 1

    df["Load On Sample"] = pd.to_numeric(df["Load On Sample"], errors="coerce")
    df["Displacement Into Surface"] = pd.to_numeric(df["Displacement Into Surface"], errors="coerce")
    d_load = df.loc[target_row, "Load On Sample"]*10**-3 - df.loc[next_row, "Load On Sample"]*10**-3
    d_disp = df.loc[target_row, "Displacement Into Surface"]*10**-9 - df.loc[next_row, "Displacement Into Surface"]*10**-9
    slope = d_load / d_disp
    p_max = df.loc[next_row, "Load On Sample"]*10**-3
    height = df.loc[target_row_height, "Displacement Into Surface"]*10**-9
    height_correction = height - 0.75 * p_max/slope
    area = 24.5 * (height_correction**2)
    hardness = p_max / area
    # Reduced_Modulus = (slope * math.pi**0.5) / (2*1.034*(area**0.5))
    # #-------------------------------------------------------------------------------------------
    # Es = sp.symbols('Es')
    # Er = Reduced_Modulus
    # nu_s = 0.3
    # nu_i = 0.07
    # Ei = 1141e9
    # equation = sp.Eq(1/Er, (1 - nu_s**2)/Es + (1 - nu_i**2)/Ei)
    # solution = sp.solve(equation, Es)
    val = hardness
    return val
    # print(f"{val:.4e}")

if __name__ == "__main__" :
    main()
