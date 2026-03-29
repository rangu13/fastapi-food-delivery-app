from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional
import math

app = FastAPI()

# DATA 

menu = [
    {"id": 1, "name": "Margherita Pizza", "price": 200, "category": "Pizza", "is_available": True},
    {"id": 2, "name": "Veg Burger", "price": 120, "category": "Burger", "is_available": True},
    {"id": 3, "name": "Coke", "price": 50, "category": "Drink", "is_available": True},
    {"id": 4, "name": "Chocolate Cake", "price": 150, "category": "Dessert", "is_available": False},
    {"id": 5, "name": "Paneer Pizza", "price": 250, "category": "Pizza", "is_available": True},
    {"id": 6, "name": "Fries", "price": 100, "category": "Snack", "is_available": True}
]

orders = []
order_counter = 1
cart = []

# MODELS

class OrderRequest(BaseModel):
    customer_name: str = Field(min_length=2)
    item_id: int = Field(gt=0)
    quantity: int = Field(gt=0, le=20)
    delivery_address: str = Field(min_length=10)
    order_type: str = "delivery"


class NewMenuItem(BaseModel):
    name: str = Field(min_length=2)
    price: int = Field(gt=0)
    category: str = Field(min_length=2)
    is_available: bool = True


class CheckoutRequest(BaseModel):
    customer_name: str
    delivery_address: str


# HELPERS 

def find_menu_item(item_id):
    for item in menu:
        if item["id"] == item_id:
            return item
    return None


def calculate_bill(price, quantity, order_type="delivery"):
    total = price * quantity
    if order_type == "delivery":
        total += 30
    return total


def filter_menu_logic(category, max_price, is_available):
    results = menu

    if category is not None:
        results = [i for i in results if i["category"].lower() == category.lower()]

    if max_price is not None:
        results = [i for i in results if i["price"] <= max_price]

    if is_available is not None:
        results = [i for i in results if i["is_available"] == is_available]

    return results


#  DAY 1 

@app.get("/")
def home():
    return {"message": "Welcome to QuickBite Food Delivery"}


@app.get("/menu")
def get_menu():
    return {"total": len(menu), "items": menu}




@app.get("/menu/filter")
def filter_menu(
    category: Optional[str] = None,
    max_price: Optional[int] = None,
    is_available: Optional[bool] = None
):
    results = filter_menu_logic(category, max_price, is_available)
    return {"count": len(results), "items": results}


@app.get("/menu/summary")
def menu_summary():
    available = [i for i in menu if i["is_available"]]
    unavailable = [i for i in menu if not i["is_available"]]
    categories = list(set([i["category"] for i in menu]))

    return {
        "total": len(menu),
        "available": len(available),
        "unavailable": len(unavailable),
        "categories": categories
    }


@app.get("/menu/search")
def search_menu(keyword: str):
    results = [i for i in menu if keyword.lower() in i["name"].lower() or keyword.lower() in i["category"].lower()]

    if not results:
        return {"message": "No items found"}

    return {"total_found": len(results), "items": results}


@app.get("/menu/sort")
def sort_menu(sort_by: str = "price", order: str = "asc"):
    if sort_by not in ["price", "name", "category"]:
        raise HTTPException(400, "Invalid sort_by")

    if order not in ["asc", "desc"]:
        raise HTTPException(400, "Invalid order")

    sorted_menu = sorted(menu, key=lambda x: x[sort_by], reverse=(order == "desc"))

    return {"sorted_by": sort_by, "order": order, "items": sorted_menu}


@app.get("/menu/page")
def paginate(page: int = 1, limit: int = 3):
    start = (page - 1) * limit
    data = menu[start:start + limit]

    total_pages = math.ceil(len(menu) / limit)

    return {
        "page": page,
        "limit": limit,
        "total": len(menu),
        "total_pages": total_pages,
        "items": data
    }


@app.get("/menu/browse")
def browse(
    keyword: Optional[str] = None,
    sort_by: str = "price",
    order: str = "asc",
    page: int = 1,
    limit: int = 4
):
    results = menu

    if keyword:
        results = [i for i in results if keyword.lower() in i["name"].lower()]

    results = sorted(results, key=lambda x: x[sort_by], reverse=(order == "desc"))

    start = (page - 1) * limit
    paginated = results[start:start + limit]

    return {
        "total": len(results),
        "page": page,
        "items": paginated
    }




@app.get("/menu/{item_id}")
def get_item(item_id: int):
    item = find_menu_item(item_id)
    if not item:
        return {"error": "Item not found"}
    return item


@app.get("/orders")
def get_orders():
    return {"total_orders": len(orders), "orders": orders}


#  DAY 2 & 3 

@app.post("/orders")
def create_order(order: OrderRequest):
    global order_counter

    item = find_menu_item(order.item_id)
    if not item:
        raise HTTPException(404, "Item not found")

    if not item["is_available"]:
        raise HTTPException(400, "Item not available")

    total = calculate_bill(item["price"], order.quantity, order.order_type)

    new_order = {
        "order_id": order_counter,
        "customer_name": order.customer_name,
        "item": item["name"],
        "quantity": order.quantity,
        "total_price": total
    }

    orders.append(new_order)
    order_counter += 1

    return new_order


#  DAY 4 

@app.post("/menu", status_code=201)
def add_menu(item: NewMenuItem):
    for m in menu:
        if m["name"].lower() == item.name.lower():
            raise HTTPException(400, "Item already exists")

    new_id = max(i["id"] for i in menu) + 1

    new_item = item.dict()
    new_item["id"] = new_id

    menu.append(new_item)
    return new_item


@app.put("/menu/{item_id}")
def update_menu(
    item_id: int,
    price: Optional[int] = None,
    is_available: Optional[bool] = None
):
    item = find_menu_item(item_id)
    if not item:
        raise HTTPException(404, "Item not found")

    if price is not None:
        item["price"] = price

    if is_available is not None:
        item["is_available"] = is_available

    return item


@app.delete("/menu/{item_id}")
def delete_menu(item_id: int):
    item = find_menu_item(item_id)
    if not item:
        raise HTTPException(404, "Item not found")

    menu.remove(item)
    return {"message": "Deleted successfully", "item": item["name"]}


#  DAY 5 

@app.post("/cart/add")
def add_to_cart(item_id: int, quantity: int = 1):
    item = find_menu_item(item_id)
    if not item:
        raise HTTPException(404, "Item not found")

    if not item["is_available"]:
        raise HTTPException(400, "Item unavailable")

    for c in cart:
        if c["item_id"] == item_id:
            c["quantity"] += quantity
            return {"message": "Updated cart", "cart": cart}

    cart.append({
        "item_id": item_id,
        "name": item["name"],
        "price": item["price"],
        "quantity": quantity
    })

    return {"message": "Added to cart", "cart": cart}


@app.get("/cart")
def get_cart():
    total = sum(i["price"] * i["quantity"] for i in cart)
    return {"cart": cart, "grand_total": total}


@app.delete("/cart/{item_id}")
def remove_cart(item_id: int):
    for c in cart:
        if c["item_id"] == item_id:
            cart.remove(c)
            return {"message": "Removed from cart"}
    raise HTTPException(404, "Item not in cart")


@app.post("/cart/checkout", status_code=201)
def checkout(data: CheckoutRequest):
    global order_counter

    if not cart:
        raise HTTPException(400, "Cart is empty")

    created_orders = []
    total = 0

    for c in cart:
        item = find_menu_item(c["item_id"])
        price = calculate_bill(item["price"], c["quantity"])

        order = {
            "order_id": order_counter,
            "customer_name": data.customer_name,
            "item": item["name"],
            "quantity": c["quantity"],
            "total_price": price
        }

        orders.append(order)
        created_orders.append(order)
        total += price
        order_counter += 1

    cart.clear()

    return {"orders": created_orders, "grand_total": total}


# DAY 6 

@app.get("/orders/search")
def search_orders(customer_name: str):
    results = [o for o in orders if customer_name.lower() in o["customer_name"].lower()]
    return {"results": results}