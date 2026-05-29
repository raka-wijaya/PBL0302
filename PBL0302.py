print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
import csv
import json
import xml.etree.ElementTree as ET

# Data produk vending machine
data = [
    {"name": "fanta", "price": 5000, "stock": 100}, 
    {"name": "kopi", "price": 6000, "stock": 200},
    {"name": "sprite", "price": 7000, "stock": 300},
    {"name": "pepsi", "price": 8000, "stock": 400},
    {"name": "air mineral", "price": 9000, "stock": 500}
]

# Membuat file CSV
with open("vending.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Product", "Price", "Stock"]) 
    for item in data:
        writer.writerow([item["name"], item["price"], item["stock"]])
print("File vending.csv anda sudah berhasil dibuat!")

# Membuat file JSON
json_data = {"products": data}
with open("vending.json", "w") as jsonfile:
    json.dump(json_data, jsonfile, indent=4)
print("File vending.json anda sudah berhasil dibuat!")

# Membuat file XML
root = ET.Element("vending")
for item in data:
    product = ET.SubElement(root, "product")
    ET.SubElement(product, "name").text = item["name"]
    ET.SubElement(product, "price").text = str(item["price"])
    ET.SubElement(product, "stock").text = str(item["stock"])

tree = ET.ElementTree(root)
with open("vending.xml", "wb") as xmlfile:
    tree.write(xmlfile)
print("File vending.XML anda sudah berhasil dibuat!")
