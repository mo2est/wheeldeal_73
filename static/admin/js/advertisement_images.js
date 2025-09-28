// Управление изображениями объявлений в админке
document.addEventListener('DOMContentLoaded', function() {
    // Инициализируем множественную загрузку файлов
    initMultipleFileUpload();
    
    // Автоматически устанавливаем порядок изображений
    const imageInlines = document.querySelectorAll('.inline-group .form-row');
    imageInlines.forEach((inline, index) => {
        const orderField = inline.querySelector('input[name$="-order"]');
        if (orderField && !orderField.value) {
            orderField.value = index + 1;
        }
    });

    // Обработчик для установки главного изображения
    const mainImageCheckboxes = document.querySelectorAll('input[name$="-is_main"]');
    mainImageCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            if (this.checked) {
                // Снимаем галочки с других чекбоксов
                mainImageCheckboxes.forEach(cb => {
                    if (cb !== this) {
                        cb.checked = false;
                    }
                });
            }
        });
    });

    // Автоматически устанавливаем первое изображение как главное, если ни одно не выбрано
    const checkedMainImages = document.querySelectorAll('input[name$="-is_main"]:checked');
    if (checkedMainImages.length === 0 && mainImageCheckboxes.length > 0) {
        mainImageCheckboxes[0].checked = true;
    }

    // Добавляем валидацию для максимального количества изображений
    const addButton = document.querySelector('.add-row a');
    if (addButton) {
        addButton.addEventListener('click', function(e) {
            const currentImages = document.querySelectorAll('.inline-group .form-row').length;
            if (currentImages >= 30) {
                e.preventDefault();
                alert('Максимальное количество изображений: 30');
                return false;
            }
        });
    }

    // Обработчик для кнопки "Add another" (если она есть)
    const addAnotherButton = document.querySelector('.add-row a, .add-row button');
    if (addAnotherButton) {
        addAnotherButton.addEventListener('click', function(e) {
            setTimeout(() => {
                // После добавления новой строки обновляем обработчики
                updateImageHandlers();
                // Переинициализируем множественную загрузку
                initMultipleFileUpload();
            }, 100);
        });
    }

    // Функция для обновления обработчиков после добавления новых строк
    function updateImageHandlers() {
        // Обновляем обработчики для главного изображения
        const mainImageCheckboxes = document.querySelectorAll('input[name$="-is_main"]');
        mainImageCheckboxes.forEach(checkbox => {
            checkbox.removeEventListener('change', handleMainImageChange);
            checkbox.addEventListener('change', handleMainImageChange);
        });

        // Обновляем обработчики для полей порядка
        const orderFields = document.querySelectorAll('input[name$="-order"]');
        orderFields.forEach(field => {
            field.removeEventListener('change', sortImages);
            field.addEventListener('change', sortImages);
        });
    }

    // Обработчик для главного изображения
    function handleMainImageChange() {
        if (this.checked) {
            const mainImageCheckboxes = document.querySelectorAll('input[name$="-is_main"]');
            mainImageCheckboxes.forEach(cb => {
                if (cb !== this) {
                    cb.checked = false;
                }
            });
        }
    }

    // Сортировка изображений по порядку
    const sortImages = function() {
        const container = document.querySelector('.inline-group');
        if (!container) return;

        const rows = Array.from(container.querySelectorAll('.form-row'));
        rows.sort((a, b) => {
            const orderA = parseInt(a.querySelector('input[name$="-order"]')?.value || 0);
            const orderB = parseInt(b.querySelector('input[name$="-order"]')?.value || 0);
            return orderA - orderB;
        });

        rows.forEach(row => container.appendChild(row));
    };

    // Сортируем при изменении порядка
    const orderFields = document.querySelectorAll('input[name$="-order"]');
    orderFields.forEach(field => {
        field.addEventListener('change', sortImages);
    });

    // Инициальная сортировка
    sortImages();
});

// Функция для добавления нового изображения
function addImageRow() {
    const addButton = document.querySelector('.add-row a');
    if (addButton) {
        addButton.click();
    }
}

// Функция для удаления изображения
function removeImageRow(button) {
    const row = button.closest('.form-row');
    if (row) {
        row.remove();
    }
}

// Функция инициализации множественной загрузки файлов
function initMultipleFileUpload() {
    // Находим все поля загрузки изображений (более широкий поиск)
    const fileInputs = document.querySelectorAll('input[type="file"]');
    console.log('Найдено полей загрузки файлов:', fileInputs.length);
    
    fileInputs.forEach((fileInput, index) => {
        console.log('Обрабатываем поле:', fileInput.name, fileInput);
        
        // Создаем контейнер для множественной загрузки
        const container = fileInput.closest('.form-row, .inline-group');
        if (!container) {
            console.log('Контейнер не найден для поля:', fileInput.name);
            return;
        }
        
        // Проверяем, не была ли уже добавлена кнопка
        if (container.querySelector('.file-upload-button')) {
            console.log('Кнопка уже добавлена для поля:', fileInput.name);
            return;
        }
        
        // Создаем кнопку для выбора файлов
        const uploadButton = document.createElement('button');
        uploadButton.type = 'button';
        uploadButton.className = 'file-upload-button';
        uploadButton.textContent = 'Выбрать несколько изображений';
        
        // Создаем контейнер для превью
        const previewContainer = document.createElement('div');
        previewContainer.className = 'file-preview';
        
        // Создаем скрытый input для множественного выбора
        const multipleFileInput = document.createElement('input');
        multipleFileInput.type = 'file';
        multipleFileInput.multiple = true;
        multipleFileInput.accept = 'image/*';
        multipleFileInput.style.display = 'none';
        
        // Вставляем элементы
        fileInput.parentNode.insertBefore(uploadButton, fileInput);
        fileInput.parentNode.insertBefore(previewContainer, fileInput);
        fileInput.parentNode.insertBefore(multipleFileInput, fileInput);
        
        // Обработчик клика по кнопке
        uploadButton.addEventListener('click', function() {
            multipleFileInput.click();
        });
        
        // Обработчик выбора файлов
        multipleFileInput.addEventListener('change', function(e) {
            handleMultipleFileSelection(e, fileInput, previewContainer, container);
        });
        
        // Обработчик drag & drop
        container.addEventListener('dragover', function(e) {
            e.preventDefault();
            container.classList.add('drag-over');
        });
        
        container.addEventListener('dragleave', function(e) {
            e.preventDefault();
            container.classList.remove('drag-over');
        });
        
        container.addEventListener('drop', function(e) {
            e.preventDefault();
            container.classList.remove('drag-over');
            
            const files = Array.from(e.dataTransfer.files).filter(file => 
                file.type.startsWith('image/')
            );
            
            if (files.length > 0) {
                handleMultipleFileSelection({target: {files: files}}, fileInput, previewContainer, container);
            }
        });
    });
}

// Функция обработки множественного выбора файлов
function handleMultipleFileSelection(event, originalInput, previewContainer, container) {
    const files = Array.from(event.target.files);
    const maxFiles = 30;
    
    if (files.length > maxFiles) {
        alert(`Максимальное количество файлов: ${maxFiles}`);
        return;
    }
    
    // Очищаем превью
    previewContainer.innerHTML = '';
    
    // Создаем новые строки для каждого файла
    files.forEach((file, index) => {
        // Создаем новую строку inline
        const newRow = createNewImageRow(container, file);
        
        // Создаем превью
        createFilePreview(file, previewContainer);
    });
    
    // Обновляем обработчики
    updateImageHandlers();
}

// Функция создания новой строки для изображения
function createNewImageRow(container, file) {
    // Находим кнопку "Add another"
    const addButton = container.querySelector('.add-row a');
    if (addButton) {
        addButton.click();
        
        // Ждем, пока новая строка появится
        setTimeout(() => {
            const newRows = container.querySelectorAll('.form-row');
            const newRow = newRows[newRows.length - 1];
            
            if (newRow) {
                const fileInput = newRow.querySelector('input[type="file"]');
                if (fileInput) {
                    // Создаем DataTransfer для установки файла
                    const dataTransfer = new DataTransfer();
                    dataTransfer.items.add(file);
                    fileInput.files = dataTransfer.files;
                    
                    // Устанавливаем порядок
                    const orderField = newRow.querySelector('input[name$="-order"]');
                    if (orderField) {
                        orderField.value = newRows.length;
                    }
                    
                    // Устанавливаем как главное, если это первое изображение
                    const mainCheckbox = newRow.querySelector('input[name$="-is_main"]');
                    if (mainCheckbox && newRows.length === 1) {
                        mainCheckbox.checked = true;
                    }
                }
            }
        }, 100);
    }
}

// Функция создания превью файла
function createFilePreview(file, container) {
    const previewItem = document.createElement('div');
    previewItem.className = 'file-preview-item';
    
    const img = document.createElement('img');
    const reader = new FileReader();
    
    reader.onload = function(e) {
        img.src = e.target.result;
    };
    reader.readAsDataURL(file);
    
    const fileName = document.createElement('div');
    fileName.className = 'file-name';
    fileName.textContent = file.name;
    
    const removeButton = document.createElement('button');
    removeButton.className = 'remove-file';
    removeButton.innerHTML = '×';
    removeButton.addEventListener('click', function() {
        previewItem.remove();
    });
    
    previewItem.appendChild(img);
    previewItem.appendChild(fileName);
    previewItem.appendChild(removeButton);
    container.appendChild(previewItem);
}
