

def parse_expense(message):
    description_parts = []
    description_complete = ""
    parts = message.strip().split()
    price = None   
    for word in parts:
        try:
            sanitized_part_price = float(word.replace(",", "."))

            if price is None:
                
                price = sanitized_part_price
            
        except ValueError:
            
            description_parts.append(word)

    description_complete = " ".join(description_parts)

    result = {"description": description_complete, "price": price}

    return result

print(parse_expense("Hoje gastei 15,50 no Almoço"))

