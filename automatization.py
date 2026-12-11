import os

def rename_files(folder_path, prefix="file_", start=1):
    """
    Переименовывает все файлы в указанной папке.
    
    :param folder_path: путь к папке
    :param prefix: префикс для новых имён
    :param start: начальный номер
    """
    # Проверяем, существует ли папка
    if not os.path.isdir(folder_path):
        print(f"Папка не найдена: {folder_path}")
        return
    
    # Получаем список файлов (только файлы, без подпапок)
    files = [f for f in os.listdir(folder_path) 
             if os.path.isfile(os.path.join(folder_path, f))]
    
    # Сортируем для стабильного порядка
    files.sort()
    
    counter = start
    for filename in files:
        old_path = os.path.join(folder_path, filename)
        
        # Сохраняем расширение
        _, ext = os.path.splitext(filename)
        
        # Формируем новое имя: prefix + номер + расширение
        new_name = f"{prefix}{counter:03d}{ext}"
        new_path = os.path.join(folder_path, new_name)
        
        # Пропускаем, если имя не изменится
        if old_path == new_path:
            counter += 1
            continue
        
        # Проверяем, чтобы не перезаписать существующий файл
        if os.path.exists(new_path):
            print(f"Пропуск: {new_name} уже существует")
            counter += 1
            continue
        
        os.rename(old_path, new_path)
        print(f"{filename}  ->  {new_name}")
        counter += 1


if __name__ == "__main__":
    # Укажите путь к папке
    folder = r"C:\Users\YourName\Documents\Files"
    
    rename_files(folder, prefix="file_", start=1)