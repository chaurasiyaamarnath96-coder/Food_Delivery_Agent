def load_document():
    with open(
        "C:\\Projects\\Food_delivery_agent\\documents\\menu.txt",
        
        "r",
        encoding="utf-8"
    ) as f:
        return f.read()