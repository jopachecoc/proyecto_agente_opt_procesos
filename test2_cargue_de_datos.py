if __name__ == "__main__":
    #file_path = "D:\DESCARGAS\AI\proyecto\cronogramaAmb.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\correcto.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\dosdos.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\tresdos.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\trescuatro.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\nulos.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\num_descrip.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\nece_3niveles.xlsx"  # cambia esto por la ruta real
    #file_path = "D:\DESCARGAS\AI\proyecto\unonomum.xlsx"  # cambia esto por la ruta real
    file_path = "D:\DESCARGAS\AI\proyecto\com.xlsx"  # cambia esto por la ruta real


    from file_loader import FileLoader
    from file_validator import FileValidator

    loader = FileLoader(file_path)
    data = loader.load_file()
    expected_columns = ["actividad", "descripcion", "necesaria"]


    if data['type'] == 'excel':
        for sheet_name, df in data['sheets'].items():
            print(f"Validando hoja: {sheet_name}")
            validator = FileValidator(df, expected_columns=expected_columns)  ## cambio
            validator.run_all()
            print(f"✔️ Hoja {sheet_name} válida con {df.shape[0]} filas.")
    else:  # CSV
        validator = FileValidator(data['data'], expected_columns=expected_columns) # cambio
        validator.run_all()
        print(f"✔️ Archivo CSV válido con {data['data'].shape[0]} filas.")

