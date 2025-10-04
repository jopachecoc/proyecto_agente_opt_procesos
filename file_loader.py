
import os
import mimetypes
import pandas as pd

SUPPORTED_EXTENSIONS = ['.xlsx', '.xls', '.csv']
MAX_FILE_SIZE_MB = 10


class FileLoaderError(Exception):
    pass

class FileLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.extension = os.path.splitext(file_path)[1].lower()

    def validate_extension(self): ## valida si el archivo carga una extension soportada
        if self.extension not in SUPPORTED_EXTENSIONS:
            raise FileLoaderError(f"Formato no soportado: {self.extension}")

    def validate_size(self): ## valida el tamaño del archivo
        file_size_mb = os.path.getsize(self.file_path) / (1024 * 1024)  
        if file_size_mb > MAX_FILE_SIZE_MB:
            raise FileLoaderError(f"Archivo excede el tamaño máximo permitido ({MAX_FILE_SIZE_MB} MB)")

    def load_file(self) -> dict:
        self.validate_extension()
        self.validate_size()

        try:
            if self.extension in ['.xlsx', '.xls']:
                excel_file = pd.ExcelFile(self.file_path)
                sheets = {
                    sheet_name: excel_file.parse(sheet_name)
                    for sheet_name in excel_file.sheet_names
                }
                return {
                    "type": "excel",
                    "sheets": sheets,
                    "sheet_names": excel_file.sheet_names,
                }

            elif self.extension == '.csv':
                df = pd.read_csv(self.file_path)
                return {
                    "type": "csv",
                    "data": df,
                    "sheet_names": ['csv_data']
                }

        except Exception as e:
            raise FileLoaderError(f"Error al cargar el archivo: {str(e)}")
