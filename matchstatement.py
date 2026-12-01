weather ="slowy"

match weather:
    case "sunny":
        print("Wear sunglasses")

    case "rainy":
        print("Carry an umbrella")

    case "snowy":
        print("Wear a coat")
        
        
    case _:
        print("Just enjoy the weather!")