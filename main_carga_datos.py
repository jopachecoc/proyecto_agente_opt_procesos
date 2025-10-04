from app.services.file_loader import FileLoader
from app.services.file_validator import FileValidator

def handle_uploaded_file(file_path: str):
    loader = FileLoader(file_path)
    data = loader.load_file()
    expected_columns = ["actividad", "descripcion", "Necesaria"]

    if data['type'] == 'excel':
        for sheet_name, df in data['sheets'].items():
            print(f"Validando hoja: {sheet_name}")
            validator = FileValidator(data['data'], expected_columns=expected_columns) # cambio
            validator.run_all()
            print(f"✔️ Hoja {sheet_name} válida con {df.shape[0]} filas.")
    else:  # CSV
        validator = FileValidator(data['data'], expected_columns=expected_columns) # cambio
        validator.run_all()
        print(f"✔️ Archivo CSV válido con {data['data'].shape[0]} filas.")




