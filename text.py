def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")

info(name="Ali", age=18, city="Cairo")
