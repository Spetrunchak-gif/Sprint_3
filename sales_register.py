class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')

        self.__name_items.remove(name)
        self.__number_items -= 1   

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
    
        if self.__number_items > 10:
            return sum(total) * 0.9
        return sum(total)

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
    
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
    
        for item in twenty_percent_tax:
            total.append(self.__item_price[item])
    
        sum_total = sum(total)
    
        if self.__number_items > 10:
            sum_total = sum_total * 0.9
        tax = sum_total * 0.2
        return tax
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
    
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
    
        for item in ten_percent_tax:
            total.append(self.__item_price[item])
    
        sum_total = sum(total)
    
        if self.__number_items > 10:
            sum_total = sum_total * 0.9
        tax = sum_total * 0.1
        return tax

    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')
    
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number}'    

# === Создаём объект класса ===
register = OnlineSalesRegisterCollector()

# === 1. Проверяем геттеры (пустой чек) ===
print("=== Геттеры (пустой чек) ===")
print(f"Товары: {register.name_items}")        # []
print(f"Количество: {register.number_items}")  # 0

# === 2. Добавляем товары ===
print("\n=== Добавление товаров ===")
register.add_item_to_cheque('чипсы')
register.add_item_to_cheque('кола')
register.add_item_to_cheque('молоко')
register.add_item_to_cheque('чипсы')  # добавим ещё раз
print(f"Товары: {register.name_items}")        # ['чипсы', 'кола', 'молоко', 'чипсы']
print(f"Количество: {register.number_items}")  # 4

# === 3. Проверяем исключения при добавлении ===
print("\n=== Проверка исключений ===")
try:
    register.add_item_to_cheque('')  # пустая строка
except ValueError as e:
    print(f"ValueError: {e}")

try:
    register.add_item_to_cheque('пицца')  # нет в справочнике
except NameError as e:
    print(f"NameError: {e}")

# === 4. Удаляем товар ===
print("\n=== Удаление товара ===")
register.delete_item_from_check('молоко')
print(f"Товары после удаления: {register.name_items}")    # ['чипсы', 'кола', 'чипсы']
print(f"Количество: {register.number_items}")             # 3

try:
    register.delete_item_from_check('хлеб')  # нет в чеке
except NameError as e:
    print(f"NameError: {e}")

# === 5. Считаем сумму чека ===
print("\n=== Сумма чека ===")
# чипсы(50) + кола(100) + чипсы(50) = 200
print(f"Сумма чека: {register.check_amount()}")  # 200

# === 6. Считаем НДС ===
print("\n=== НДС ===")
# 20%: чипсы(50) + кола(100) + чипсы(50) = 200 → НДС = 200 * 0.2 = 40
print(f"НДС 20%: {register.twenty_percent_tax_calculation()}")  # 40.0
# 10%: товаров нет → 0
print(f"НДС 10%: {register.ten_percent_tax_calculation()}")     # 0.0
print(f"Общий НДС: {register.total_tax()}")                     # 40.0

# === 7. Проверяем номер телефона ===
print("\n=== Номер телефона ===")
print(register.get_telephone_number(9995553020))  # +79995553020

try:
    register.get_telephone_number('9995553020')  # строка вместо числа
except ValueError as e:
    print(f"ValueError: {e}")

try:
    register.get_telephone_number(999555302011)  # больше 10 цифр
except ValueError as e:
    print(f"ValueError: {e}")    