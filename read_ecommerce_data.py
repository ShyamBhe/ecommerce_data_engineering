from pathlib import Path

import pandas as pd


WORKBOOK = Path(__file__).with_name("ecommerce_messy_data.xlsx")


def read_workbook(path: Path) -> dict[str, pd.DataFrame]:
    workbook = pd.ExcelFile(path)
    return {
        sheet_name: pd.read_excel(path, sheet_name=sheet_name)
        for sheet_name in workbook.sheet_names
    }


def main() -> None:
    sheets = read_workbook(WORKBOOK)

    for sheet_name, df in sheets.items():

        print(f"\n{'=' * 50}")
        print(f"DATASET: {sheet_name}")
        print(f"{'=' * 50}")

        # 1. Dataset dimensions
        print("\n1. Dataset shape:")
        print(df.shape)

        # 2. Column names
        print("\n2. Column names:")
        print(df.columns.tolist())

        # 3. Data types and non-null counts
        print("\n3. Dataset information:")
        df.info()

        # 4. Statistical summary
        print("\n4. Statistical summary:")
        print(df.describe(include="all").to_string())

        # 5. Missing values
        print("\n5. Missing values:")
        print(df.isnull().sum())

        # 6. Duplicate records
        print("\n6. Duplicate rows:")
        print(df.duplicated().sum())

        # 7. Data types of specific columns
        print(df["quantity"].dtype)

        #8. Unique values in the 'quantity' column
        print(df["quantity"].unique())
        #9. unique value counts in the 'quantity' column
        print(df["quantity"].value_counts(dropna=False))

        #10. Quantity count
        print("Quantity count:", df["quantity"].count())

        print("Total rows:", len(df))

        print("All quantity values:")
        print(df["quantity"].value_counts(dropna=False).sum())

if __name__ == "__main__":
    main()
