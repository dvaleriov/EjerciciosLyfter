sales = [
    {
        "date": "11/05/26",
        "customer_email" : "dvalerio@gmail.com",
        "items" : [
        {
            "name" : "Lava Lamp",
            "upc" : "ITEM-453",
            "unit_price" : 65.76,
        },
        {
            "name" : "Iron",
            "upc" : "ITEM-342",
            "unit_price" : 32.45,
        },
        {
            "name" : "Bastektball",
            "upc" : "ITEM-432",
            "unit_price" : 12.54,
        },
        ],
    }, 
        {
        "date": "11/05/26",
        "customer_email" : "fcespedes@gmail.com",
        "items" : [
        {
            "name" : "Lava Lamp",
            "upc" : "ITEM-453",
            "unit_price" : 65.76,
        },
        {
            "name" : "Key_holder",
            "upc" : "ITEM-23",
            "unit_price" : 5.42,
        },
        ],
    },
        {
        "date": "10/05/26",
        "customer_email" : "oguzman@gmail.com",
        "items" : [
        {
            "name" : "Key_holder",
            "upc" : "ITEM-23",
            "unit_price" : 3.42,
        },
        {
            "name" : "Bastektball",
            "upc" : "ITEM-432",
            "unit_price" : 17.54,
        },
        ],
    },
    ]
#Creo el diccionario nuevo 
total_of_sales ={}

for sale in sales: #Se recorre la primer lista
    for item in sale["items"]:# Se recorre la lista dentro con key items

        #Se crean variables para mejor entendimiento 
        upc = item["upc"]
        unit_price = item["unit_price"]

        #Se hace la condicion para sumar los values a los keys que ya estan en el nuevo diccionario
        if upc in total_of_sales:
            total_of_sales[upc] += unit_price
        else:
            total_of_sales[upc] = unit_price
        
print(total_of_sales)        


