import sqlite3

def get_connection():
    connection = sqlite3.Connection("vendors.db")
    connection.execute("PRAGMA foreign_keys=ON")
    return connection

def add_vendor(vendor_name,location):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
                INSERT INTO Vendor(vendor_name,location)
                VALUES(?,?)""", (vendor_name,location))
        connection.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        connection.rollback()
        print("Transaction failed due to: ",e)
        return None
    finally:
        connection.close()
        
def add_trade(vendor_id,product_name,quantity,amount):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute("""
                INSERT INTO Trade(vendor_id,product_name,quantity,amount)
                VALUES(?,?,?,?)""", (vendor_id,product_name,quantity,amount))
        connection.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        connection.rollback()
        print("Transaction failed due to: ",e)
        return None
    finally:
        connection.close()

def get_vendor(vendor_id=None,vendor_name=None):
    connection=get_connection()
    cursor = connection.cursor()
    try:
        if vendor_name is not None and vendor_id is not None:
            raise ValueError("Provide either vendor_id or vendor_name, not both")
        
        if vendor_name:
            cursor.execute("""
                        SELECT * FROM Vendor
                        WHERE vendor_name=?""", (vendor_name,))
        elif vendor_id is not None:
            cursor.execute("""
                        SELECT * FROM Vendor
                        WHERE vendor_id=?""", (vendor_id,))
        else:
            raise ValueError("Provide vendor_id or vendor_name")
        return cursor.fetchall()
    finally:
        connection.close()

def get_all_vendors():
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute("""
                SELECT * FROM Vendor""")
        return cursor.fetchall()
    finally:
        connection.close()

def get_vendor_trades(vendor_id=None,vendor_name=None):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        if vendor_name is not None and vendor_id is not None:
            raise ValueError("Provide either vendor_name or vendor_id, not both")
        
        if vendor_name:
            cursor.execute("""
                    SELECT Vendor.vendor_id, Trade.trade_id, Vendor.vendor_name, Trade.product_name, Trade.quantity, Trade.amount
                    FROM Vendor
                    INNER JOIN Trade
                    ON Vendor.vendor_id=Trade.vendor_id
                    WHERE Vendor.vendor_name=?""", (vendor_name,))
        elif vendor_id is not None:
            cursor.execute("""
                    SELECT Vendor.vendor_id, Trade.trade_id, Vendor.vendor_name, Trade.product_name, Trade.quantity, Trade.amount
                    FROM Vendor
                    INNER JOIN Trade
                    ON Vendor.vendor_id=Trade.vendor_id
                    WHERE Vendor.vendor_id=?""", (vendor_id,))
        else:
            raise ValueError("Provide vendor_id or vendor_name")
        return cursor.fetchall()
    finally:
        connection.close()

def get_all_vendor_trades():
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute("""
                    SELECT Vendor.vendor_id, Trade.trade_id, Vendor.vendor_name, Trade.product_name, Trade.quantity, Trade.amount
                    FROM Vendor
                    LEFT JOIN Trade
                    ON Vendor.vendor_id = Trade.vendor_id""")
        return cursor.fetchall()
    finally:
        connection.close()
# def update_trade(vendor_name, product_name=None, quantity=None, amount=None):
#     connection=get_connection()
#     cursor=connection.cursor()
#     try:
#         cursor.execute("""
#                 SELECT Vendor.vendor_id, Trade.trade_id, Vendor.vendor_name, Trade.product_name, Trade.quantity, Trade.amount
#                 FROM Vendor
#                 INNER JOIN Trade
#                 ON Vendor.vendor_id=Trade.vendor_id
#                 WHERE Vendor.vendor_name=?
#                 AND Trade.product_name=?""", (vendor_name,product_name))
#         return cursor.fetchall()
#     finally:
#         connection.close()
def update_vendors(old_vendor_name, vendor_name=None, location=None):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        if not vendor_name and not location:
            print("Provide atleast one of the fields")
            return False
        cursor.execute("""
            SELECT vendor_id FROM Vendor
            WHERE vendor_name=?""",(old_vendor_name,))
        
        vendor=cursor.fetchall()

        if len(vendor)==0:
            print("No matching vendor found")
            return False
        if len(vendor)>1:
            print("Multiple matching vendors found")
            return False
        
        vendor_id=vendor[0][0]

        if vendor_name and location:
            cursor.execute("""
                UPDATE Vendor
                SET vendor_name=?,
                location=?
                WHERE vendor_id=?""",(vendor_name,location,vendor_id))
        elif vendor_name:
            cursor.execute("""
                UPDATE Vendor
                SET vendor_name=?
                WHERE vendor_id=?""",(vendor_name,vendor_id))
        elif location:
            cursor.execute("""
                UPDATE Vendor
                SET location=?
                WHERE vendor_id=?""",(location,vendor_id))
        connection.commit()
        return cursor.rowcount
    
    except sqlite3.Error as e:
        connection.rollback()
        print("Update fails: ",e)
        return None
    finally:
        connection.close()

def delete_trade(vendor_name,product_name):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute("""
            SELECT Vendor.vendor_id, Trade.trade_id, Vendor.vendor_name, Trade.product_name, Trade.quantity, Trade.amount
            FROM Vendor
            INNER JOIN Trade
            ON Vendor.vendor_id=Trade.vendor_id
            WHERE Vendor.vendor_name=?
            AND Trade.product_name=? """, (vendor_name,product_name))
        trades=cursor.fetchall()
        if len(trades)==0:
            print("No matching records found")
            return False
        elif len(trades)>1:
            print("Multiple matching records found")
            return False
        else:
            trade_id=trades[0][1]
            cursor.execute("""
                DELETE FROM Trade
                WHERE trade_id=?""",(trade_id,))
            connection.commit()
            return True
    except sqlite3.Error as e:
        connection.rollback()
        print("Deletion Failed",e)
        return None
    finally:
        connection.close()

def delete_Vendor(vendor_name,location):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute("""
            SELECT vendor_id FROM Vendor
            WHERE vendor_name=?
            AND location=?""",(vendor_name,location))
        vendor=cursor.fetchall()

        if len(vendor)==0:
            print("No vendor found")
            return False
        elif len(vendor)>1:
            print("Multiple matching vendors found")
            return False

        vendor_id=vendor[0][0]

        cursor.execute("""
            SELECT trade_id FROM Trade
            WHERE vendor_id=?""",(vendor_id,))
        
        trade=cursor.fetchall()

        if len(trade)>0:
            print("Cannot delete vendor because trade records exist")
            return False
        else:
            cursor.execute("""
                DELETE FROM Vendor
                WHERE vendor_id=?""",(vendor_id,))
            connection.commit()
            return True
    except sqlite3.Error as e:
        connection.rollback()
        print("Deletion Failed",e)
        return None
    finally:
        connection.close()