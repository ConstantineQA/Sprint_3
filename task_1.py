class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    #геттеры для __name_items и __number_items
    @property  
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    
    #добавляет товары в чек
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price.keys():
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    #удаляет товар из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1

    #считает сумму товаров из чека
    def check_amount(self):
        total = []
        summ_total = 0
        for name in self.__name_items:
            if name in self.__item_price.keys():
                total.append(self.__item_price[name])
        summ_total = sum(total)
        if self.__number_items > 10:
            summ_total *= 0.9
        return summ_total  

    #вычисляет ндс для товаров из чека со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = [] 
        summ_nds_20 = 0

        #перебираю товары из чека, товары с 20% добавляю в список twenty_percent_tax        
        for name in self.__name_items:
            if name in self.__tax_rate and self.__tax_rate[name] == 20:
                twenty_percent_tax.append(name)

        #добавляю цены товаров из twenty_percent_tax в total 
        for name in twenty_percent_tax:
            if name in self.__item_price.keys():
                total.append(self.__item_price[name])

        summ_nds_20 = sum(total)*0.2
        if self.__number_items > 10:
            summ_nds_20 *= 0.9
        return summ_nds_20

    #вычисляет ндс для товаров из чека со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        summ_nds_10 = 0

        for name in self.__name_items:
            if name in self.__tax_rate and self.__tax_rate[name] == 10:
                ten_percent_tax.append(name)

        for name in ten_percent_tax:
            if name in self.__item_price.keys():
                total.append(self.__item_price[name])

        summ_nds_10 = sum(total)*0.1
        if self.__number_items > 10:
            summ_nds_10 *= 0.9
        return summ_nds_10


    #возвращает сумму ндс для товаров в чеке
    def total_tax(self):
        total_tax = self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        return total_tax

    #возвращает номер телефона пользователя
    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f"+7{telephone_number}"