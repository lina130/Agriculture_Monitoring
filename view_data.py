import sqlite3

# Connect to the database
conn = sqlite3.connect('dht11_data.db')
c = conn.cursor()

# Execute a query
c.execute('SELECT * FROM sensor_data')

# Fetch all results
results = c.fetchall()
for row in results:
    print(row)
    
print("\nFinish!")
# Close the connection
conn.close()