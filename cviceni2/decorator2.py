def log(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@log
def ahoj(jmeno):
    print(f'Ahoj, {jmeno}!')

@log
def cau():
    print("Čau, jak se máš?")


if __name__ == "__main__":
    ahoj("Vlado")
    cau()