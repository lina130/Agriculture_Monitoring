import sqlite3

# Connect to the database
conn = sqlite3.connect('dht11_data.db')
c = conn.cursor()

# Execute the SQL statement to delete all data
c.execute('DELETE FROM sensor_data')
print("Finish!")
# Commit the transaction
conn.commit()

# Close the connection
conn.close()