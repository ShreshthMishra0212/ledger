import sqlite3
from database import(
    add_vendor, add_trade, get_vendor, get_all_vendors, get_vendor_trades, get_all_vendor_trades, update_vendors,
    delete_trade, delete_Vendor)

# connection = sqlite3.Connection("vendors.db")
# connection.execute("PRAGMA foreign_keys=ON")
# cursor = connection.cursor()


# new_vendor = add_vendor("usul","arrakis")
# new_trade = add_trade(2,"water",2,1000)
# result = update_vendors("Jesse", location="Caladan")
# result = delete_trade("usul", "water")
# result = delete_Vendor("Jesse", "Caladan")
# result = delete_Vendor("usul", "arrakis")
# result = delete_Vendor("usul", "arrakis")

# print("All vendors:", get_all_vendors())
# print("Vendor by ID:", get_vendor(vendor_id=1))
# print("Vendor by name:", get_vendor(vendor_name="Jesse"))
# print("All vendors trades: ",get_all_vendor_trades())
# print("Trade by ID: ",get_vendor_trades(vendor_id=2))
# print("Trade by vendor_name: ",get_vendor_trades(vendor_name="usul"))
# print("Update result:", result)
# print("Updated vendor:", get_vendor(vendor_id=1))
# print("Deletion result:", result)
# print("Remaining trades:", get_vendor_trades(vendor_id=2))
# print("Deletion result:", result)
# print("Vendor:", get_vendor(vendor_id=2))


# print("Deletion result:", result)
# print("Vendor after deletion:", get_vendor(vendor_id=2))

# database_integrity check
# connection = sqlite3.connect("vendors.db")

# cursor = connection.cursor()

# cursor.execute("PRAGMA integrity_check")
# print("Database integrity:", cursor.fetchall())

# cursor.execute("PRAGMA foreign_key_check")
# print("Foreign key check:", cursor.fetchall())

# connection.close()

#schema check
# connection = sqlite3.connect("vendors.db")
# cursor = connection.cursor()

# cursor.execute("""
#     SELECT sql FROM sqlite_master
#     WHERE type='table'
#     AND name IN ('Vendor', 'Trade')
# """)

# for table in cursor.fetchall():
#     print(table[0])

# connection.close()