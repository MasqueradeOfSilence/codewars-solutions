def mango(quantity, price):
    num_free_mangoes = quantity // 3
    num_paid_mangoes = quantity - num_free_mangoes
    return price * num_paid_mangoes
​