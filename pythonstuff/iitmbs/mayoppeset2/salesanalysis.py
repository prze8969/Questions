def analyse_sales_data(sales_data, task):
    if task=="total_revenue":
        print(sum(t['revenue'] for t in sales_data))
    elif task=="product_wise_total_units_and_revenue":
        ansd={}
        for l in sales_data:
            if not l['product_id'] in ansd:
                ansd[l['product_id']]= (l['units_sold'],l['revenue'])
            else:
                a=ansd[l['product_id']][0]+l['units_sold']
                b=ansd[l['product_id']][1]+l['revenue']
                ansd[l['product_id']]=(a,b)
        print(ansd)
    elif task=="top_selling_product":
        ansd={}
        for l in sales_data:
            if not l['product_id'] in ansd:
                ansd[l['product_id']]= (l['units_sold'],l['revenue'])
            else:
                a=ansd[l['product_id']][0]+l['units_sold']
                b=ansd[l['product_id']][1]+l['revenue']
                ansd[l['product_id']]=(a,b)
        top = max(ansd , 
                         key = lambda k : (ansd[k])
                         )
        print(top)
        
        





sales_data = [
   {"product_id": "P101", "units_sold": 50, "revenue": 400},
   {"product_id": "P102", "units_sold": 30, "revenue": 900},
   {"product_id": "P101", "units_sold": 70, "revenue": 600},
   {"product_id": "P103", "units_sold": 120, "revenue": 600}
]

analyse_sales_data(
        sales_data,
        "total_revenue"
)

analyse_sales_data(
        sales_data,
        "product_wise_total_units_and_revenue"
    )

data = [
    {"product_id": "A", "units_sold": 10, "revenue": 100},
    {"product_id": "B", "units_sold": 20, "revenue": 220},
    {"product_id": "A", "units_sold": 5, "revenue": 50},
    {"product_id": "C", "units_sold": 15, "revenue": 120},
    {"product_id": "B", "units_sold": 10, "revenue": 90},
    {"product_id": "A", "units_sold": 2, "revenue": 20},
    {"product_id": "C", "units_sold": 15, "revenue": 140},
]

analyse_sales_data(data[:3], "total_revenue")

analyse_sales_data(
        sales_data,
        "top_selling_product"
    )