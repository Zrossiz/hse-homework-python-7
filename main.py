# Я исправил возраст в исходнике с 0.67 на 67
# думаю, это ошибка ввода данных

# Traceback (most recent call last):
#   File "/Users/zrossiz/Desktop/hse/homework9999/main.py", line 43, in <module>
#     customers_list = load_customers_from_csv(input_csv)
#   File "/Users/zrossiz/Desktop/hse/homework9999/main.py", line 28, in load_customers_from_csv
#     customer = Customer(name, device_type, browser, sex, age, bill, region)
#   File "/Users/zrossiz/Desktop/hse/homework9999/main.py", line 7, in __init__
#     self.age = int(age)
# ValueError: invalid literal for int() with base 10: '0.67'


class Customer:
    def __init__(self, name, device_type, browser, sex, age, bill, region):
        self.name = name.strip()
        self.device_type = device_type.strip()
        self.browser = browser.strip()
        self.sex = sex.strip()
        self.age = int(age)
        self.bill = float(bill)
        self.region = region.strip()

    def get_description(self):
        sex_str = "женского пола" if self.sex.lower() == "female" else "мужского пола"
        description = (f"Пользователь {self.name} {sex_str}, {self.age} лет "
                       f"совершил{'а' if self.sex.lower() == 'female' else ''} покупку на "
                       f"{int(self.bill)} у.е. с {self.device_type} браузера {self.browser}. "
                       f"Регион, из которого совершалась покупка: {self.region}.")
        return description


def load_customers_from_csv(file_path):
    customers = []
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines[1:]:
            parts = line.strip().split(',')
            if len(parts) == 7:
                name, device_type, browser, sex, age, bill, region = parts
                customer = Customer(name, device_type, browser, sex, age, bill, region)
                customers.append(customer)
    return customers


def write_descriptions_to_txt(customers, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        for customer in customers:
            f.write(customer.get_description() + '\n')


if __name__ == "__main__":
    input_csv = "/Users/zrossiz/Desktop/hse/homework9999/web_clients_correct.csv"
    output_txt = "/Users/zrossiz/Desktop/hse/homework9999/res.csv"

    customers_list = load_customers_from_csv(input_csv)
    write_descriptions_to_txt(customers_list, output_txt)

    print(f"Готово! Описания сохранены в файл {output_txt}.")
