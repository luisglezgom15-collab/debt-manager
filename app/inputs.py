from decimal import Decimal, InvalidOperation

def get_integer(input_prompt):
    while True:
        try:
            return int(input(input_prompt))
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

def get_money(input_prompt):
    while True:
        try:
            value = Decimal(input(input_prompt))

            if not value.is_finite():
                raise ValueError

            if value.as_tuple().exponent < -2:
                print("Ingrese una cantidad válida con máximo dos decimales.")
                continue

            return value

        except InvalidOperation:
            print("Por favor, ingrese un número entero válido.")
        except ValueError:
            print("Ingrese una cantidad numérica válida.")

def get_debt_data():
    person = input("Ingrese el nombre de la persona: ").strip()

    if not person:
        raise ValueError("El nombre de la persona no puede estar vacío.")

    amount = get_money("Ingrese el monto de la deuda: ")

    if amount <= 0:
        raise ValueError("El monto de la deuda no puede ser cero o negativo.")

    paid = get_money("Ingrese el monto pagado: ")

    if paid < 0:
        raise ValueError("El monto pagado no puede ser negativo.")

    if paid > amount:
        raise ValueError("El monto pagado no puede superar el monto de la deuda.")

    return {
        "person": person,
        "amount": amount,
        "paid": paid,
    }

def get_update_data():
    new_amount = get_money("Ingrese el nuevo monto de la deuda: ")

    if new_amount <= 0:
        raise ValueError("El monto de la deuda no puede ser cero o negativo.")

    new_paid = get_money("Ingrese el nuevo monto pagado: ")

    if new_paid < 0:
        raise ValueError("El monto pagado no puede ser negativo.")

    if new_paid > new_amount:
        raise ValueError("El monto pagado no puede superar el monto de la deuda.")

    return {
        "new_amount": new_amount,
        "new_paid": new_paid,
    }