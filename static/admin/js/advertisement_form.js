// Конфигурация категорий
const CATEGORY_CONFIG = {
    disk: { 
        keywords: ['диск', 'diski', 'disk', 'колес', 'wheel'],
        fields: '.disk-parameter'
    },
    tire: { 
        keywords: ['шин', 'shiny', 'tire', 'шина', 'tyre'],
        fields: '.tire-parameter'
    }
};

// Кэш элементов DOM
let domCache = {
    categorySelect: null,
    subcategorySelect: null,
    diskFields: null,
    tireFields: null
};

function initializeDOMElements() {
    domCache = {
        categorySelect: document.querySelector('#id_category'),
        subcategorySelect: document.querySelector('#id_subcategory'),
        diskFields: document.querySelectorAll('.disk-parameter'),
        tireFields: document.querySelectorAll('.tire-parameter')
    };
}

function categorizeSelection(categoryText) {
    const text = categoryText?.toLowerCase() || '';
    
    for (const [type, config] of Object.entries(CATEGORY_CONFIG)) {
        if (config.keywords.some(keyword => text.includes(keyword))) {
            return type;
        }
    }
    return null;
}

function toggleFields(fields, show) {
    const displayValue = show ? 'block' : 'none';
    fields.forEach(field => {
        const fieldRow = field.closest('.form-row, .field-box');
        fieldRow && (fieldRow.style.display = displayValue);
    });
}

function toggleParameterFields() {
    if (!domCache.categorySelect) return;
    
    const selectedCategory = domCache.categorySelect.options[domCache.categorySelect.selectedIndex];
    const categoryType = categorizeSelection(selectedCategory?.text);
    
    // Сначала скрываем все
    toggleFields(domCache.diskFields, false);
    toggleFields(domCache.tireFields, false);
    
    // Показываем нужные
    if (categoryType === 'disk') {
        toggleFields(domCache.diskFields, true);
    } else if (categoryType === 'tire') {
        toggleFields(domCache.tireFields, true);
    }
}

// updateSubcategories остается без изменений, но можно добавить кэширование
async function updateSubcategories() {
    if (!domCache.categorySelect || !domCache.subcategorySelect) return;
    
    const selectedCategoryId = domCache.categorySelect.value;
    const currentSubcategoryId = domCache.subcategorySelect.value; // Сохраняем текущее значение
    domCache.subcategorySelect.innerHTML = '<option value="">---------</option>';
    
    if (!selectedCategoryId) return;
    
    try {
        // Получаем CSRF токен
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value || 
                         document.querySelector('meta[name=csrf-token]')?.getAttribute('content');
        
        const response = await fetch(`/api/category/${selectedCategoryId}/subcategories/`, {
            method: 'GET',
            headers: {
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/json',
            },
            credentials: 'same-origin'
        });
        
        if (!response.ok) throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        
        const data = await response.json();
        
        if (data.subcategories && data.subcategories.length > 0) {
            data.subcategories.forEach(subcategory => {
                const option = document.createElement('option');
                option.value = subcategory.id;
                option.textContent = subcategory.name;
                domCache.subcategorySelect.appendChild(option);
            });

            // Восстанавливаем ранее выбранную подкатегорию
            if (currentSubcategoryId) {
                domCache.subcategorySelect.value = currentSubcategoryId;
            }
        } else {
            // Если нет подкатегорий, добавляем сообщение
            const option = document.createElement('option');
            option.value = '';
            option.textContent = 'Нет подкатегорий';
            option.disabled = true;
            domCache.subcategorySelect.appendChild(option);
        }
    } catch (error) {
        console.error('Ошибка загрузки подкатегорий:', error);
        console.error('URL:', `/api/category/${selectedCategoryId}/subcategories/`);
        console.error('CSRF Token:', document.querySelector('[name=csrfmiddlewaretoken]')?.value);
        
        // В случае ошибки показываем сообщение
        const option = document.createElement('option');
        option.value = '';
        option.textContent = `Ошибка загрузки: ${error.message}`;
        option.disabled = true;
        domCache.subcategorySelect.appendChild(option);
    }
}

// Примечание: нельзя подменять значение select на произвольное, иначе Django ChoiceField не пройдет валидацию

// Показываем/скрываем поля для ввода произвольных значений
function toggleOtherFields() {
    // Поля для дисков
    const diskFields = [
        { select: 'manufacturer', other: 'manufacturer_other' },
        { select: 'diameter', other: 'diameter_other' },
        { select: 'bolt_pattern', other: 'bolt_pattern_other' },
        { select: 'center_bore', other: 'center_bore_other' },
        { select: 'offset', other: 'offset_other' },
        { select: 'width', other: 'width_other' }
    ];
    
    // Поля для шин
    const tireFields = [
        { select: 'tire_manufacturer', other: 'tire_manufacturer_other' },
        { select: 'tire_width', other: 'tire_width_other' },
        { select: 'tire_height', other: 'tire_height_other' },
        { select: 'tire_diameter', other: 'tire_diameter_other' },
        { select: 'load_index', other: 'load_index_other' },
        { select: 'speed_index', other: 'speed_index_other' },
        { select: 'season', other: 'season_other' }
    ];
    
    // Обрабатываем поля дисков
    diskFields.forEach(field => {
        const selectElement = document.querySelector(`#id_${field.select}`);
        const otherFieldElement = document.querySelector(`#id_${field.other}`);
        const otherFieldContainer = otherFieldElement ? otherFieldElement.closest('.form-row, .field-box') : null;
        
        if (otherFieldContainer) {
            // Скрываем поле по умолчанию
            otherFieldContainer.style.display = 'none';
            
            // Показываем если выбрано "Другое"
            if (selectElement && selectElement.value === 'other') {
                otherFieldContainer.style.display = 'block';
            }
        }
    });
    
    // Обрабатываем поля шин
    tireFields.forEach(field => {
        const selectElement = document.querySelector(`#id_${field.select}`);
        const otherFieldElement = document.querySelector(`#id_${field.other}`);
        const otherFieldContainer = otherFieldElement ? otherFieldElement.closest('.form-row, .field-box') : null;
        
        if (otherFieldContainer) {
            // Скрываем поле по умолчанию
            otherFieldContainer.style.display = 'none';
            
            // Показываем если выбрано "Другое"
            if (selectElement && selectElement.value === 'other') {
                otherFieldContainer.style.display = 'block';
            }
        }
    });
}

// Функция для обработки ввода в поля "Другое"
function handleOtherFieldInput(fieldName, otherFieldName) {
    const selectElement = document.querySelector(`#id_${fieldName}`);
    const otherFieldElement = document.querySelector(`#id_${otherFieldName}`);
    
    if (!selectElement || !otherFieldElement) return;
    
    // Добавляем обработчик ввода
    otherFieldElement.addEventListener('input', function() {
        const value = this.value.trim();
        // Ничего не меняем в select; сервер прочитает значение из *_other при select === 'other'
    });
    
    // Добавляем обработчик потери фокуса
    otherFieldElement.addEventListener('blur', function() {
        const value = this.value.trim();
        // Ничего не меняем в select
    });
}

// Нормализуем selects перед отправкой формы: любые неразрешенные значения -> 'other'
function normalizeSelectsOnSubmit(formElement) {
    if (!formElement) return;
    const fields = [
        'manufacturer', 'diameter', 'bolt_pattern', 'center_bore', 'offset', 'width',
        'tire_manufacturer', 'tire_width', 'tire_height', 'tire_diameter', 'load_index', 'speed_index', 'season'
    ];
    formElement.addEventListener('submit', function() {
        fields.forEach(name => {
            const select = document.querySelector(`#id_${name}`);
            if (!select) return;
            const values = Array.from(select.options).map(o => o.value);
            if (!values.includes(select.value)) {
                // Если по каким-то причинам значение не из списка — откатываем на 'other'
                if (values.includes('other')) {
                    select.value = 'other';
                }
            }
        });
    });
}

// Инициализация
document.addEventListener('DOMContentLoaded', function() {
    initializeDOMElements();
    toggleParameterFields();
    // Загружаем подкатегории для уже выбранной категории при редактировании
    if (domCache.categorySelect && domCache.categorySelect.value) {
        updateSubcategories();
    }
    toggleOtherFields();
    
    if (domCache.categorySelect) {
        domCache.categorySelect.addEventListener('change', function() {
            toggleParameterFields();
            updateSubcategories();
        });
    }
    
    // Добавляем обработчики для всех полей "Другое"
    const allSelectFields = [
        'manufacturer', 'diameter', 'bolt_pattern', 'center_bore', 'offset', 'width',
        'tire_manufacturer', 'tire_width', 'tire_height', 'tire_diameter', 'load_index', 'speed_index', 'season'
    ];
    
    allSelectFields.forEach(fieldName => {
        const selectElement = document.querySelector(`#id_${fieldName}`);
        if (selectElement) {
            selectElement.addEventListener('change', toggleOtherFields);
        }
    });
    
    // Настраиваем обработчики для полей "Другое"
    const otherFieldMappings = [
        { select: 'manufacturer', other: 'manufacturer_other' },
        { select: 'diameter', other: 'diameter_other' },
        { select: 'bolt_pattern', other: 'bolt_pattern_other' },
        { select: 'center_bore', other: 'center_bore_other' },
        { select: 'offset', other: 'offset_other' },
        { select: 'width', other: 'width_other' },
        { select: 'tire_manufacturer', other: 'tire_manufacturer_other' },
        { select: 'tire_width', other: 'tire_width_other' },
        { select: 'tire_height', other: 'tire_height_other' },
        { select: 'tire_diameter', other: 'tire_diameter_other' },
        { select: 'load_index', other: 'load_index_other' },
        { select: 'speed_index', other: 'speed_index_other' },
        { select: 'season', other: 'season_other' }
    ];
    
    otherFieldMappings.forEach(mapping => {
        handleOtherFieldInput(mapping.select, mapping.other);
    });
    
    // Нормализация перед submit
    const adminForm = document.querySelector('form');
    normalizeSelectsOnSubmit(adminForm);
});

// Глобальные функции для совместимости
window.toggleParameterFields = toggleParameterFields;
window.updateSubcategories = updateSubcategories;