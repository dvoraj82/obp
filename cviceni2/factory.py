from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        ...

class CardPayment(Payment):
    def pay(amount):
        print(f'Zaplaceno {amount} kartou')

class CashPayment(Payment):
    def pay(amount):
        print(f'Zaplaceno {amount} hotove')

def payment_factory(payment_type):
    types = {
        "card": CardPayment()
        "cash": CashPayment()
    }
    return types.get(payment_type)


class PaymentProcessor:
    def pay(self, payment_type, amount):
        obj = payment_factory(payment_type)
        obj.pay(amount)

if __name__ == "__main__":
    processor = PaymentProcessor()
    processor.pay("card", 100)
    processor.pay("paypal", 200)
    processor.pay("bank", 300)