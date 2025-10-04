
import pandas as pd

class FileValidationError(Exception):
    pass

class FileValidator:
    def __init__(self, df: pd.DataFrame, min_columns: int = 3, min_rows: int = 1, expected_columns: list = None):
        self.df = df
        self.min_columns = min_columns
        self.min_rows = min_rows
        self.expected_columns = expected_columns

    def validate_not_empty(self):
        if self.df.empty:
            raise FileValidationError("El archivo está vacío.")

    def validate_minimum_shape(self):
        if self.df.shape[1] < self.min_columns:
            raise FileValidationError(f"El archivo debe tener al menos {self.min_columns} columnas.")
        if self.df.shape[0] < self.min_rows:
            raise FileValidationError(f"El archivo debe tener al menos {self.min_rows} filas.")

    def validate_column_names(self):
        if self.expected_columns:
            actual_columns = list(self.df.columns)
            if actual_columns != self.expected_columns:
                raise FileValidationError(f"Las columnas no coinciden con las esperadas.\n"
                                          f"Esperadas: {self.expected_columns}\n"
                                          f"Encontradas: {actual_columns}")

    def validate_no_missing_values(self):
        if self.expected_columns:
            missing_mask = self.df[self.expected_columns].isnull()
            if missing_mask.any().any():
                rows_with_missing = self.df[missing_mask.any(axis=1)]
                raise FileValidationError(f"Hay filas con datos faltantes en las columnas requeridas: {self.expected_columns}.\n"
                                          f"Filas con errores:\n{rows_with_missing}")
    
    def validate_no_missing_values(self):
        if self.expected_columns:
            missing_mask = self.df[self.expected_columns].isnull()
            if missing_mask.any().any():
                rows_with_missing = self.df[missing_mask.any(axis=1)]
                raise FileValidationError(
                    f"Hay filas con datos faltantes en las columnas requeridas: {self.expected_columns}.\n"
                    f"Filas con errores:\n{rows_with_missing}"
                )
            
    def validate_column_types(self):                    
        # Validar que col1 sea numérica
        col1 = self.expected_columns[0]
        if not pd.api.types.is_numeric_dtype(self.df[col1]):
            raise FileValidationError(f"La columna '{col1}' debe ser numérica.")

        # Validar que col2 sea texto (string)
        col2 = self.expected_columns[1]
        if not self.df[col2].apply(lambda x: isinstance(x, str) or pd.isna(x)).all():
            raise FileValidationError(f"La columna '{col2}' debe contener solo texto, no filas con numeros (string).")

        # Validar que col3 solo tenga "si" o "no"
        col3 = self.expected_columns[2]
        valid_values = {"si", "no"}

        normalized_values = (
            self.df[col3]
            .dropna()
            .astype(str)
            .str.strip()
            .str.lower()
        )

        unique_vals = set(normalized_values.unique())
        invalid_values = unique_vals - valid_values

        if invalid_values:
            raise FileValidationError(
                f"La columna '{col3}' solo debe contener los valores 'si' o 'no'.\n"
                f"Valores no permitidos encontrados: {invalid_values}"
    )


#        # Validar que col3 solo tenga "si" o "no"
#        col3 = self.expected_columns[2]
#        valid_values = {"si", "no"}
#        unique_vals = set(self.df[col3].dropna().str.lower().unique())
#        if not unique_vals.issubset(valid_values):
#            raise FileValidationError(f"La columna '{col3}' solo debe contener los valores 'si' o 'no'. "
#                f"Se encontraron: {unique_vals}")


  





    def run_all(self):
        self.validate_not_empty()
        self.validate_minimum_shape()
        self.validate_column_names()
        self.validate_no_missing_values()
        self.validate_no_missing_values()
        self.validate_column_types()





